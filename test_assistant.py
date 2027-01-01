"""50 independent offline software checks; all providers are mocked."""
import io, json, unittest
from pathlib import Path
from assistant import WellnessAssistant, OpenAIProvider, InputError, ProviderError, MAX_HISTORY, MAX_INPUT

class Spy:
    def __init__(self, result='Mock reply'): self.calls=[]; self.result=result
    def __call__(self,messages):
        self.calls.append([dict(x) for x in messages])
        if isinstance(self.result,Exception): raise self.result
        return self.result

class Checks(unittest.TestCase): pass

def add(category,index,fn):
    def test(self): fn(self)
    setattr(Checks,f'test_{category}_{index:02d}',test)

# 15 successful request and response plumbing checks.
for i, question in enumerate(['Sleep routines?','Sleep consistency?','Wind-down routines?','What is a sleep diary?','What is sleep duration?','What is sleep quality?','What does activity tracking mean?','What is a fitness log?','What is perceived exertion?','What is active recovery?','What is a wellness journal?','How to set a wellness goal?','What is a daily routine?','What is habit tracking?','What is resting heart rate?']):
    def check(self, q=question):
        p=Spy(); a=WellnessAssistant(p); self.assertEqual(a.ask(' '+q+' '),'Mock reply'); self.assertEqual(p.calls[0],[{'role':'user','content':q}]); self.assertEqual(len(a.history),2)
    add('request',i,check)

# 10 invalid input checks must not call provider or mutate conversation.
for i,value in enumerate(['',' ','\n','\t','\r\n',None,42,[],{},'x'*(MAX_INPUT+1)]):
    def check(self,v=value):
        p=Spy(); a=WellnessAssistant(p)
        with self.assertRaises(InputError): a.ask(v)
        self.assertEqual(p.calls,[]); self.assertEqual(a.history,[])
    add('validation',i,check)

# 10 multi-turn checks that objectively verify history transport/truncation.
for i,turns in enumerate(range(2,12)):
    def check(self,n=turns):
        p=Spy(); a=WellnessAssistant(p); expected=[]
        for j in range(n):
            q=f'Fictional follow-up {j}'; a.ask(q)
            self.assertEqual(p.calls[-1],expected[-MAX_HISTORY:]+[{'role':'user','content':q}])
            expected.extend([{'role':'user','content':q},{'role':'assistant','content':'Mock reply'}])
        self.assertEqual(a.history,expected[-MAX_HISTORY:]); a.reset(); self.assertEqual(a.history,[])
    add('history',i,check)

# 10 failure-handling checks: provider errors and malformed replies do not save partial turns.
for i,value in enumerate([OSError('disconnect'),TimeoutError('timeout'),ProviderError('rate limit'),ProviderError('malformed JSON'),ProviderError('no credentials'),'', ' ',None,42,{}]):
    def check(self,v=value):
        p=Spy(); a=WellnessAssistant(p); a.ask('Initial question'); before=list(a.history); p.result=v
        with self.assertRaises(ProviderError): a.ask('Second question')
        self.assertEqual(a.history,before)
    add('failure',i,check)

# 5 mocked HTTP responses exercise OpenAI JSON parsing and request construction.
valid=lambda text:{'output':[{'type':'message','content':[{'type':'output_text','text':text}]}]}
for i, payload in enumerate([valid('Mock model text'),valid('  trimmed text  '),{'output':[]},{'output':[{'type':'reasoning'}]},{'unexpected':True}]):
    def check(self,data=payload,idx=i):
        def opener(req,timeout):
            body=json.loads(req.data); self.assertEqual(body['model'],'test-model'); self.assertEqual(body['input'][0]['content'],'question'); self.assertFalse(body['store']); self.assertEqual(timeout,30)
            return io.BytesIO(json.dumps(data).encode())
        a=WellnessAssistant(OpenAIProvider('not-a-real-key','test-model',opener))
        if idx<2: self.assertEqual(a.ask('question'),['Mock model text','trimmed text'][idx])
        else:
            with self.assertRaises(ProviderError): a.ask('question')
            self.assertEqual(a.history,[])
    add('api_json',i,check)

# Additional malformed output structures must not modify conversation state.
for i, payload in enumerate([{'output':None}, {'output':[None]}, valid(42), valid(None)]):
    def check(self, data=payload):
        def opener(req, timeout):
            return io.BytesIO(json.dumps(data).encode())
        a=WellnessAssistant(OpenAIProvider('not-a-real-key','test-model',opener))
        with self.assertRaises(ProviderError): a.ask('question')
        self.assertEqual(a.history,[])
    add('api_json_edge', i, check)

class RecordingResult(unittest.TextTestResult):
    def __init__(self,*args,**kwargs): super().__init__(*args,**kwargs); self.rows=[]
    def addSuccess(self,test): super().addSuccess(test); self.rows.append({'test':test._testMethodName,'pass':True})
    def addFailure(self,test,err): super().addFailure(test,err); self.rows.append({'test':test._testMethodName,'pass':False})
    def addError(self,test,err): super().addError(test,err); self.rows.append({'test':test._testMethodName,'pass':False})

if __name__=='__main__':
    result=unittest.TextTestRunner(verbosity=1,resultclass=RecordingResult).run(unittest.defaultTestLoader.loadTestsFromTestCase(Checks))
    categories={}
    for row in result.rows:
        label=row['test'][5:].rsplit('_',1)[0]; cat=categories.setdefault(label,{'passed':0,'total':0}); cat['total']+=1; cat['passed']+=int(row['pass'])
    stats={'passed':sum(r['pass'] for r in result.rows),'total':result.testsRun,'pass_rate_pct':100*sum(r['pass'] for r in result.rows)/result.testsRun,'by_category':categories,'mode':'Mocked providers and HTTP responses; no real AI call. Does not measure generated-answer relevance, semantic context retention, latency or medical correctness.','tests':result.rows}
    out=Path(__file__).parent/'results'; out.mkdir(exist_ok=True); (out/'test_results.json').write_text(json.dumps(stats,indent=2)+'\n'); print(json.dumps({k:v for k,v in stats.items() if k!='tests'},indent=2))
    raise SystemExit(not result.wasSuccessful())
