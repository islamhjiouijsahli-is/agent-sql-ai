from types import SimpleNamespace
from llm_agent import repondre
from agent import OUTILS


def test_appels_outils():
    class Message:
        def __init__(self, nom=None, args='{}', contenu=None):
            self.content = contenu
            self.tool_calls = [SimpleNamespace(id=nom, function=SimpleNamespace(name=nom, arguments=args))] if nom else []
        def model_dump(self, **kwargs):
            return {'role': 'assistant', 'content': self.content, 'tool_calls': [
                {'id': c.id, 'type': 'function', 'function': vars(c.function)} for c in self.tool_calls]}
    reponses = iter([Message('get_schema'), Message('run_sql', '{"query":"SELECT COUNT(*) FROM incidents","params":[]}'), Message(contenu='40 incidents')])
    def create(**kwargs):
        if kwargs['messages'][-1]['role'] == 'tool' and kwargs['messages'][-1]['tool_call_id'] == 'run_sql':
            assert '[[40]]' in kwargs['messages'][-1]['content']
        return SimpleNamespace(choices=[SimpleNamespace(message=next(reponses))])
    client = SimpleNamespace(chat=SimpleNamespace(completions=SimpleNamespace(create=create)))
    assert repondre('Combien d incidents ?', OUTILS, client) == '40 incidents'
