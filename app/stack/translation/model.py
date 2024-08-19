from transformers import AutoTokenizer, AutoModelForSeq2SeqLM,pipeline
import os
import torch 
from nltk import sent_tokenize
import sys
from server_logger import get_custom_logger
LOGGER = get_custom_logger(__name__)

dir_path = os.path.dirname(os.path.realpath(__file__))
class translator(object):
    def __init__(self):
        self.path = f'{dir_path}/weights'
        self.tokenizer = AutoTokenizer.from_pretrained(self.path)
        self.model = AutoModelForSeq2SeqLM.from_pretrained(self.path).to("cuda:0")
        self.translator = pipeline('translation', model=self.model, tokenizer=self.tokenizer, src_lang='arz_Arab', tgt_lang='eng_Latn',max_length = 1024,device=0)
    def translate_ar(self,text,scr_lang,trg_lang):
        # Encode the input text
        self.tokenizer.src_lang=scr_lang
        inputs = self.tokenizer(text, return_tensors="pt").to("cuda:0")
        # Generate translation
        trans_ids = self.model.generate(**inputs,forced_bos_token_id=self.tokenizer.convert_tokens_to_ids(trg_lang),num_beams=3,early_stopping=True,do_sample=False,max_length=1024)
        translate = self.tokenizer.batch_decode(trans_ids, skip_special_tokens=True,clean_up_tokenization_spaces=True)
        return translate
    def translate_ar_en(self,txt,scr_lang,trg_lang):
        segments = sent_tokenize(txt)
        translate=[]
        for piece in segments:
            output=self.translate_ar(piece,scr_lang,trg_lang)
            translated_text = output[0]
            translate.append(translated_text)
        result = ' '.join(translate)
        return result
    def __call__(self,txt,scr_lang,trg_lang):
        result = self.translate_ar_en(txt,scr_lang,trg_lang)
        return result
if __name__ == "__main__":
    translator = translator()
    scr_lang='arz_Arab'
    trg_lang='eng_Latn'
    txt=str("\u0643\u062a\u0628- \u0645\u062d\u0645\u062f \u0631\u0628\u064a\u0639\n\n\u0646\u0634\u0631 \u0645\u0648\u0642\u0639 \"Football Benchmark\"\u060c \u0627\u0644\u0645\u062a\u062e\u0635\u0635 \u0641\u0649 \u0623\u0631\u0642\u0627\u0645 \u0648\u0625\u062d\u0635\u0627\u0626\u064a\u0627\u062a \u0643\u0631\u0629 \u0627\u0644\u0642\u062f\u0645\u060c \u0642\u0627\u0626\u0645\u0629 \u0627\u0644\u0623\u0646\u062f\u064a\u0629 \u0627\u0644\u0623\u063a\u0644\u064a \u0641\u0649 \u0627\u0644\u0639\u0627\u0644\u0645\u060c \u0648\u0641\u0642\u0627 \u0644\u0622\u062e\u0631 \u062a\u062d\u062f\u064a\u062b \u0641\u0649 \u0623\u0633\u0639\u0627\u0631 \u0627\u0644\u0644\u0627\u0639\u0628\u064a\u0646 \u0639\u0646 \u0634\u0647\u0631 \u0641\u0628\u0631\u0627\u064a\u0631 \u0627\u0644\u062c\u0627\u0631\u064a\u060c \u0648\u062c\u0627\u0621 \u0645\u0627\u0646\u0634\u0633\u062a\u0631 \u0633\u064a\u062a\u064a \u0627\u0644\u0625\u0646\u062c\u0644\u064a\u0632\u064a \u0639\u0644\u0649 \u0631\u0623\u0633 \u0627\u0644\u0642\u0627\u0626\u0645\u0629.\n\n\u0648\u062a\u0635\u062f\u0631 \u0641\u0631\u064a\u0642 \u0645\u0627\u0646\u0634\u0633\u062a\u0631 \u0633\u064a\u062a\u064a \u0627\u0644\u0625\u0646\u062c\u0644\u064a\u0632\u064a \u0627\u0644\u0642\u0627\u0626\u0645\u0629 \u0628\u0642\u064a\u0645\u0629 1.3 \u0645\u0644\u064a\u0627\u0631 \u064a\u0648\u0631\u0648\u060c \u0641\u064a\u0645\u0627 \u064a\u0623\u062a\u064a \u0641\u0631\u064a\u0642 \u0623\u0631\u0633\u0646\u0627\u0644 \u0641\u0649 \u0627\u0644\u0645\u0631\u0643\u0632 \u0627\u0644\u062b\u0627\u0646\u064a \u0628\u0642\u064a\u0645\u0629 1.1 \u0645\u0644\u064a\u0627\u0631 \u064a\u0648\u0631\u0648.\n\n\u0642\u0627\u0626\u0645\u0629 \u0623\u063a\u0644\u064a 10 \u0623\u0646\u062f\u064a\u0629 \u0641\u064a \u0627\u0644\u0639\u0627\u0644\u0645\n\n\u0645\u0627\u0646\u0634\u0633\u062a\u0631 \u0633\u064a\u062a\u064a - 1.38 \u0645\u0644\u064a\u0627\u0631 \u064a\u0648\u0631\u0648\n\n\u0627\u0631\u0633\u0646\u0627\u0644 - 1.18 \u0645\u0644\u064a\u0627\u0631 \u064a\u0648\u0631\u0648\n\n\u0631\u064a\u0627\u0644 \u0645\u062f\u0631\u064a\u062f - 1.13 \u0645\u0644\u064a\u0627\u0631 \u064a\u0648\u0631\u0648\n\n\u0644\u064a\u0641\u0631\u0628\u0648\u0644 - 1.020 \u0645\u0644\u064a\u0627\u0631 \u064a\u0648\u0631\u0648\n\n\u0628\u0631\u0634\u0644\u0648\u0646\u0629 - 1.014 \u0645\u0644\u064a\u0627\u0631 \u064a\u0648\u0631\u0648\n\n\u0628\u0627\u064a\u0631\u0646 \u0645\u064a\u0648\u0646\u062e - 1.012 \u0645\u0644\u064a\u0627\u0631 \u064a\u0648\u0631\u0648\n\n\u0628\u0627\u0631\u064a\u0633 \u0633\u0627\u0646 \u062c\u064a\u0631\u0645\u0627\u0646 - 981 \u0645\u0644\u064a\u0648\u0646 \u064a\u0648\u0631\u0648\n\n\u062a\u0634\u064a\u0644\u0633\u064a - 979 \u0645\u0644\u064a\u0648\u0646 \u064a\u0648\u0631\u0648\n\n\u0645\u0627\u0646\u0634\u0633\u062a\u0631 \u064a\u0648\u0646\u0627\u064a\u062a\u062f - 876 \u0645\u0644\u064a\u0648\u0646 \u064a\u0648\u0631\u0648\n\n\u062a\u0648\u062a\u0646\u0647\u0627\u0645 - 823 \u0645\u0644\u064a\u0648\u0646 \u064a\u0648\u0631\u0648")
    result = translator(txt,scr_lang,trg_lang)
    LOGGER.info("translator : ", result)