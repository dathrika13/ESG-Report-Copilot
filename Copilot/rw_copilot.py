import configparser

import os
from openai import OpenAI
from .semantic_search import SemanticSearch, quesType

quesTypeMap = { 'text' : quesType.comp, 'boolean' : quesType.ToF, 'radiogroup' : quesType.choice,
               'dropdown' : quesType.choice}
optSet = {'dropdown', 'radiogroup'}

cwd = os.getcwd()+"/Copilot/"  #check how to make build scripts
class rwCopilot:
    def __init__(self):
        self.config = configparser.ConfigParser()
        self.config.read(cwd+'config.ini')
        self.semanticSearch = SemanticSearch(config = self.config['SemanticSearch'])

    def load(self):
        ###load CoPilot
        self.OpenAICl = OpenAI(api_key=self.config['OpenAI']['api_key'])
        self.semanticSearch.load()
        self.semanticSearch.OpenAICl = self.OpenAICl

    def processJson(self, assesJson = {}):
        ansJson = []
        ques = assesJson['pages'][0]['elements']
        for _q in ques:
            if _q['type'] in optSet:
                ansGen = self.semanticSearch.generateAnswer(question = _q['title'], type = quesTypeMap[_q['type']], choices=_q['choices'])
                if not ansJson:
                    ansJson += [{_q['name']: None}]
                else:
                    ansJson += [{_q['name']: ansGen}]
            else:
                ansGen = self.semanticSearch.generateAnswer(question = _q['title'], type = quesTypeMap[_q['type']])
                ansJson += [{_q['name']:ansGen}]

        print(ansJson)
        return ansJson









