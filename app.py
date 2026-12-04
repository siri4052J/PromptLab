import os
import json
from dataclasses import asdict
import streamlit as st
import pandas as pd
from dotenv import load_dotenv
from ai_engine import Engine, DEFAULT_MODEL
from database import History

load_dotenv()
st.set_page_config(page_title='PromptLab | AI Engineering Studio',page_icon='⚗️',layout='wide')
st.markdown('''<style>.block-container{max-width:1150px;padding-top:2rem} [data-testid="stMetric"]{background:#171e30;border:1px solid #303b52;border-radius:12px;padding:14px} h1{letter-spacing:-1.5px}</style>''',unsafe_allow_html=True)
history=History()
with st.sidebar:
    st.title('⚗️ PromptLab')
    st.caption('AI ENGINEERING STUDIO / V1.1')
    key=st.text_input('Groq API key',type='password',placeholder='Uses .env if left blank') or os.getenv('GROQ_API_KEY','')
    model=st.text_input('Model ID',os.getenv('GROQ_MODEL',DEFAULT_MODEL))
    st.caption('Live requests use Groq. Free-tier limits apply. Never enter confidential data.')
    st.markdown('[Get a Groq API key](https://console.groq.com/keys)')
    save=st.checkbox('Save comparisons locally',value=True)
    st.caption('History is stored unencrypted on this computer. This app is intended for single-user local use.')
st.title('PromptLab | AI Engineering Studio')
st.caption('Design better prompts. Generate · Refine · Compare · Evaluate')
lab,results,archive=st.tabs(['01 / Prompt studio','02 / Evaluation','03 / History'])

def engine():
    if not key: raise ValueError('Add your Groq API key in the sidebar or .env file.')
    return Engine(key,model)

def failure(exc):
    # Avoid displaying raw provider errors that could contain credentials.
    if isinstance(exc,ValueError): st.error('Invalid input, missing key, or invalid model output. Check configuration and retry.')
    else: st.error(f'Request failed ({type(exc).__name__}). Check API key, model ID, internet and rate limits.')

with lab:
    task=st.text_area('Original task or prompt',height=150,placeholder='Explain binary search to a beginner...',max_chars=12000)
    technique=st.selectbox('Prompt technique',['Structured / role-based','Zero-shot','Few-shot','Constraint-driven'])
    examples=st.text_area('Examples (required for few-shot)',max_chars=8000) if technique=='Few-shot' else ''
    if st.button('Generate / optimise prompt',type='primary'):
        if not task.strip() or (technique=='Few-shot' and not examples.strip()): st.warning('Enter a task and examples if using few-shot.')
        else:
            try:
                with st.spinner('Refining your prompt…'):
                    r=engine().optimise(task,technique,examples)
                st.session_state['draft']={'task':task,'technique':technique,'model':model,'optimised':r.text,'optimisation':asdict(r)}
                st.session_state['edited_prompt']=r.text
            except Exception as exc: failure(exc)
    if 'draft' in st.session_state:
        d=st.session_state['draft']
        st.caption('Comparison uses the original task saved when this draft was generated.')
        st.text_area('Saved original task',value=d['task'],disabled=True)
        edited=st.text_area('Optimised prompt (editable)',key='edited_prompt',height=220,max_chars=16000)
        if st.button('Run both prompts and evaluate'):
            if not edited.strip(): st.warning('Enter an optimised prompt.')
            else:
                try:
                    e=engine()
                    with st.spinner('Generating two answers and evaluating…'):
                        a=e.run(d['task']); b=e.run(edited); sa,sb,judge=e.evaluate(d['task'],a.text,b.text)
                    record={'task':d['task'],'technique':d['technique'],'model':model,'optimised':edited,'original_response':asdict(a),'optimised_response':asdict(b),'original_scores':sa,'optimised_scores':sb,'judge_metrics':{'seconds':judge.seconds,'tokens':judge.tokens}}
                    st.session_state['result']=record
                    if save: history.save(d['task'],record)
                    st.success('Comparison complete. Open the Evaluation tab.')
                except Exception as exc: failure(exc)
with results:
    r=st.session_state.get('result')
    if not r: st.info('Run a comparison in the Prompt studio to see results.')
    else:
        st.caption(f"Model: {r['model']} | Technique: {r['technique']}")
        metrics=['relevance','clarity','completeness','correctness']
        a,b=r['original_scores'],r['optimised_scores']
        x,y,z=st.columns(3)
        x.metric('Original score',f'{sum(a[m] for m in metrics)/4:.1f}/10')
        y.metric('Optimised score',f'{sum(b[m] for m in metrics)/4:.1f}/10')
        z.metric('Score change',f'{sum(b[m]-a[m] for m in metrics)/4:+.1f}')
        st.bar_chart(pd.DataFrame({'Original':[a[m] for m in metrics],'Optimised':[b[m] for m in metrics]},index=metrics),stack=False,y_label='Score / 10')
        st.subheader('Efficiency comparison')
        original, optimised = r['original_response'], r['optimised_response']
        def reduction(before, after):
            if before is None or after is None or before <= 0:
                return 'N/A'
            return f'{100 * (before-after)/before:+.1f}%'
        p,q=st.columns(2)
        p.metric('Token reduction',reduction(original['tokens'],optimised['tokens']))
        q.metric('Latency reduction',reduction(original['seconds'],optimised['seconds']))
        st.caption('Positive reduction means fewer tokens or lower latency. Metrics cover answer generation only, excluding optimisation and judging.')
        change=sum(b[m]-a[m] for m in metrics)/4
        st.info(f"Quality score change: {change:+.2f}/10. Compare quality and efficiency together; a refined prompt is not guaranteed to improve every metric.")
        st.caption('AI-judge estimates, not verified ground truth. Candidate order is randomised to reduce position bias.')
        for col,label,resp,score in zip(st.columns(2),['Original','Optimised'],[r['original_response'],r['optimised_response']],[a,b]):
            with col:
                st.subheader(label)
                st.caption(f"{resp['seconds']} s · {resp['tokens'] if resp['tokens'] is not None else 'N/A'} total tokens")
                with st.container(height=340, border=True):
                    st.markdown(resp['text'])
                st.write(score['rationale'])
        st.download_button('Export comparison JSON',json.dumps(r,indent=2),'promptlab-comparison.json','application/json')
with archive:
    rows=history.list()
    st.metric('Saved comparisons',len(rows))
    if rows:
        for row in rows:
            with st.expander(f"#{row['id']} · {row['created']} UTC · {row['task'][:70]}"):
                st.write(row['task']); st.code(row['optimised'],language=None)
                st.download_button('Export run',json.dumps(row,indent=2),f"run-{row['id']}.json",key=f"download-{row['id']}")
        if st.checkbox('Confirm deletion of all local history') and st.button('Clear history'):
            history.clear(); st.rerun()
    else: st.info('No saved comparisons yet.')
