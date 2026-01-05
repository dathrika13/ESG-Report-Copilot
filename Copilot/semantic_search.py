

import errno
import os.path
import pandas as pd
import pickle
import tensorflow_hub as hub

from enum import Enum, auto
# from sklearn.neighbors import NearestNeighbors

cwd = os.getcwd()+"/Copilot/"
retTypePrompt = [
        "Now answer the query below by replying either true or false as per you understanding from given information above, your answer should just be either the word 'true' or word 'false'",
        "Now answer the below query by replying a compact value which is typically an integer. " \
        "The reply should be only a single word with value.",
        "Now answer the below query as which I can write in the answer section,Try to answer in few sentences only",
        "Now answer the query below by picking one of the 'options' provided below. The options are provided in the format '[id] option' in each line (for ex:[[0]option_0\n[1]option_1] " \
        "reply only the option and nothing else."]

sysInstruct= "You are helping a person fill their companies ESG report. Asnwer the user's query based only on some related" \
                  "information they provide."
userPrompt = "I have shortlisted some information from our company and will be providing you. I am providing them below in each line in the format[information/question,value] below:\n\n"

class quesType(Enum):
    ToF = 0                 ##type yes or no
    comp = auto()           ##type compact, generally as integer or short text based question
    desc = auto()           ##type descriptive as in a short text kind
    choice = auto()         ##type choice, as in pick from one of the choices

class SemanticSearch():
    global retTypePrompt
    def __init__(self, config):
        self.config = config
        self.model_dir = cwd+self.config['model_dir']
        self.model_name = self.config['model_name']
        if self.model_name == None:
            self.model_name = "default"

        self.em_url = self.config['em_url']
        self.embd = None
        self.nn = None
        self.OpenAICl = None


    def loadModel(self):
        if not os.path.isdir(self.model_dir):
            raise FileNotFoundError(
                errno.ENOENT, os.strerror(errno.ENOENT), self.model_dir)

        self.model_loc = self.model_dir + self.model_name + ".pkl"
        if os.path.isfile(self.model_loc):
            self.nn = pickle.load(open(self.model_loc,'rb'))
            return

        if self.model_name != "default":
            print("Model not found in the location, Trying tp load default model")
            self.model_name = "default"
            self.loadModel()
            return

        raise FileNotFoundError(
                errno.ENOENT, os.strerror(errno.ENOENT), self.model_loc)
    def loadQue(self):
        self.data_df = pd.read_csv(cwd+self.config['que_loc'])
    def  load(self):
        self.loadQue()
        self.loadModel()
        self.embd = hub.load(self.em_url)
    def getAnswer(self, ques_prompt): #To-Do check how to have a common load and ask only ques_prompt
        answer_gpt = self.OpenAICl.chat.completions.create(model=self.config['gptModel'],
                                          messages=[{"role": "system", "content": sysInstruct},
                                                    {"role": "user", "content": ques_prompt}],
                                          stream=False, max_tokens=512, n=1, temperature=0.2, )
        answer = answer_gpt.choices[0].message.content
        return answer

    def processAnswer(self, ans , type, choices):
        if ans == 'None':
            return None
        if type == quesType.ToF:
            if ans == 'true':
                return True
            elif ans == 'false':
                return False
        elif type == quesType.choice:
            if int(ans[1]):
                ans_id = int(ans[1])
                if 0 <= int(ans_id) < len(choices):
                    return choices[ans_id]
            return None
        elif type == quesType.desc:
            return ans
        elif type == quesType.comp:
                return ans
        return None
    def generateAnswer(self, question, type=quesType.comp, choices=[""]):
        print(self.embd)
        q_emb = self.embd([question])
        neighbors = self.nn.kneighbors(q_emb, return_distance=False)[0]
        ques_prompt = ( "First forget all the information you have from before conversation and only use below details."
                        "I have shortlisted some information from our company and will be providing you. "
                       "I am providing them below in each line in the format[information/question,value] below:\n\n")
        for ques in neighbors:
            ques_prompt += "[" + self.data_df.iloc[ques, 1] + "," + self.data_df.iloc[ques, 3] + "]\n \n"

        ques_prompt += ("Your task is to reply to the 'Query' as requested below.\n Don't add any additonal words other than the ones needed to reply to the 'Query' asked."
                        "Also, just reply the word 'None' if you don't have enough information")
        ques_prompt += retTypePrompt[type.value] + "\n"
        if type == quesType.choice:
            for i in range(len(choices)):
                ques_prompt += "["+ str(i) + "]" + choices[i] + "\n"

        ques_prompt += "\n\n" + f"Query: {question}\n\n"

        ans = self.getAnswer(ques_prompt)
        return self.processAnswer(ans = ans, type = type, choices = choices)