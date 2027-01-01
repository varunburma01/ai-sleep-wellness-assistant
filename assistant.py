"""Educational chat application with injectable provider and explicit error handling."""
import json, os, urllib.request

MAX_INPUT=600
MAX_HISTORY=12
INSTRUCTIONS=('You are a general educational sleep and wellness information assistant. '
              'Be concise, do not diagnose or prescribe, do not give restrictive dieting advice, '
              'and encourage a qualified clinician for concerning symptoms. '
              'Ask for clarification when needed. Use only the conversation context provided. '
              'Do not claim to measure or infer health conditions.')

class InputError(ValueError): pass
class ProviderError(RuntimeError): pass

def parse_response(data):
    try:
        chunks=[c['text'] for item in data['output'] if item.get('type')=='message'
                for c in item.get('content',[]) if c.get('type')=='output_text']
        if not all(isinstance(chunk, str) for chunk in chunks):
            raise ValueError('invalid text chunk')
        text='\n'.join(chunks).strip()
        if not text: raise ValueError('empty response')
        return text
    except (KeyError,TypeError,ValueError,AttributeError) as error:
        raise ProviderError('The model returned an unsupported or empty response.') from error

class OpenAIProvider:
    def __init__(self,api_key,model,opener=urllib.request.urlopen):
        self.key=api_key; self.model=model; self.opener=opener
    def __call__(self, messages):
        if not self.key or not self.model: raise ProviderError('Set OPENAI_API_KEY and OPENAI_MODEL first.')
        data={'model':self.model,'instructions':INSTRUCTIONS,'input':messages,'store':False}
        request=urllib.request.Request('https://api.openai.com/v1/responses',json.dumps(data).encode(),
                    {'Authorization':f'Bearer {self.key}','Content-Type':'application/json'})
        try:
            with self.opener(request,timeout=30) as response: raw=json.loads(response.read())
        except (OSError,ValueError) as error:
            raise ProviderError('The model request failed. No conversation update was saved.') from error
        return parse_response(raw)

class DemoProvider:
    """Deliberately simulated output. It does not generate personalized health advice."""
    def __call__(self,messages):
        return 'DEMO (mock response): Your message was received. Enable an API model for an actual response.'

class WellnessAssistant:
    def __init__(self, provider):
        self.provider=provider; self.history=[]
    def ask(self, message):
        if not isinstance(message,str): raise InputError('Enter text.')
        message=message.strip()
        if not message: raise InputError('Enter a nonempty question.')
        if len(message)>MAX_INPUT: raise InputError(f'Limit messages to {MAX_INPUT} characters.')
        request=[dict(x) for x in self.history[-MAX_HISTORY:]]+[{'role':'user','content':message}]
        try:
            reply=self.provider(request)
        except ProviderError: raise
        except (OSError,TimeoutError) as error: raise ProviderError('The model request failed.') from error
        if not isinstance(reply,str) or not reply.strip(): raise ProviderError('The model returned an empty response.')
        reply=reply.strip()
        self.history=(self.history+[{'role':'user','content':message},{'role':'assistant','content':reply}])[-MAX_HISTORY:]
        return reply
    def reset(self): self.history=[]
