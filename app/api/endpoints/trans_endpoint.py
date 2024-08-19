import sys
from flask import Flask, jsonify, request

from translation.model import translator
from server_logger import get_custom_logger
LOGGER = get_custom_logger(__name__)

class translate(object):
    def __init__(self):
        self.translation=translator()
    def trans(self,text,scr_lang,trg_lang):
        if scr_lang=='ar' and trg_lang=='en':
            translation = self.translation(text,'arz_Arab','eng_Latn')
        elif scr_lang=='en' and trg_lang=='ar':
            translation=self.translation(text,'eng_Latn','arb_Arab')
        # elif len(scr_lang)==8:
        #     translation=self.translation(text,scr_lang,trg_lang)
        else:
            LOGGER.error(f'Error: unknown language {scr_lang}')
            return ""
        return translation
    
    def __call__(self, request):
        # TODO missing error handler
        try:
            text=request.json.get("text")
            id=request.json.get("id")
            scr_lang=request.json.get("scr_lang")
            trg_lang=request.json.get("trg_lang")

            assert type(text) == str, f"Text should be a string, got {type(text)}"
            assert len(text) != 0, f"Text should not be empty"
            assert scr_lang in ["ar","en"], f"Supported languages are [ar,en], got {scr_lang}"
            assert trg_lang in ["ar","en"], f"Supported languages are [ar,en], got {trg_lang}"
            assert scr_lang !=None and trg_lang !=None, f"Language should be mentioned in"
            assert id != None and text != None, f"Not valid request"

        except Exception as e:
            LOGGER.error(str(e))
            return jsonify({"error": str(e)}), 400 #client error

        try:
            trans = self.trans(text,scr_lang,trg_lang)
        except Exception as e:
            LOGGER.error(str(e))
            return jsonify({"error": str(e)}), 500 #server error
        return jsonify(
            {
                "id": id,
                "translation": trans
                }
            ), 200
    
if __name__ == '__main__':
    translate=translate()
    dummy_request = {"id": "123sdrf",
                 "text": 'At a hearing called for by the UN General Assembly, Jasmine Moussa, the legal advisor for the Egyptian Ministry of Foreign Affairs, appeared before the International Court of Justice (ICJ) on Wednesday, 21 February.\n\nThe UN General Assembly in 2022 requested the ICJ to provide an advisory opinion on the legal ramifications of Israeli policies and actions in the occupied Palestinian territories, including East Jerusalem.\n\nThis oral proceeding will involve more nations and international organisations than any other since the world\u2019s top court started operations in 1946, involding 52 nations and three international organizations.\n\nSignificance of the court hearing\n\nThis request asks the court to undertake a legal review of the Occupied Palestinian Territories (OPT) crisis, focusing on the application of international humanitarian and human rights laws in the current context.\n\nIt also seeks an evaluation of Israel\u2019s actions in the OPT against international standards, including those related to discrimination, and the possibility of applying international criminal law, specifically regarding crimes against humanity like apartheid and persecution.\n\nThe upcoming International Court of Justice hearings represent a significant opportunity for a comprehensive legal examination of the consequences of Israel\u2019s decades-long occupation and its impact on the Palestinian people, as highlighted by Human Rights Watch Senior Legal Advisor Clive Baldwin\n\n\u201cThis marks the first time the International Court of Justice will comprehensively examine the legal implications of Israel\u2019s decades-long occupation and its impact on the Palestinian people,\u201d stated Clive Baldwin, senior legal advisor at Human Rights Watch.\n\n\u201cGovernments participating in the hearings have an opportunity to draw attention to the serious violations committed by Israeli authorities against Palestinians, potentially including crimes against humanity such as apartheid and persecution.\u201d\n\nAlthough ICJ advisory opinions lack binding force, they hold considerable moral and legal influence. They can contribute to the formation of customary international law, which is legally binding on states.\n\nA breakdown of Egypt\u2019s participation\n\nIn her participation in the ICJ advisory opinion on Israeli violations in Palestine on Wednesday, Moussa stated that Palestinians living under Israeli occupation have suffered for seventy-five years from indiscriminate violence, collective punishment, forced relocation, and unimaginable levels of daily human suffering.\n\nShe also emphasised the \u201cbrutal onslaught\u201d that Israel has been carrying out in Gaza, where nearly 2.3 million people have been forcibly relocated and displaced in defiance of international humanitarian law, and 29,000 innocent civilians have lost their lives.\n\nAdditionally, Moussa drew attention to Israel\u2019s purposeful and determined efforts to weaponize starvation, obstruct humanitarian supplies, and impose a siege in order to make life in Gaza unlivable.\n\n\u201cIsrael is deliberately and wantonly creating conditions that are intended to make life in Gaza impossible, imposing siege and starvation, including by impeding humanitarian access,\u201d Moussa underscored.\n\nIn addition, Moussa emphasised Israeli illegal actions in the West Bank, including intensifying attacks, limiting access, demolishing homes as a method of punishment, and encouraging settler aggression that has driven out entire communities.\n\nAccording to Moussa, \u201ca wider policy that seeks to dispossess the Palestinians of their land and assert Israeli sovereignty over it\u201d includes Israel\u2019s continued egregious violations of international law.\n\nShe recalled that twenty years prior, representatives of Palestine had presented Israel\u2019s aggressive colonisation and settlement strategy to the court, which at the time had resulted in the movement of 400,000 illegal settlers into the occupied Palestinian lands.\n\nShe also said that the number is currently 750,000 and that the goal of these actions is to change the situation of the occupied territories.\n\n\u201cHow can such practices which were described by several participants as crimes against humanity be consistent with any notion of human rights and human dignity in the 21st century?\u201d she added.\n\nShe forewarned that Israel\u2019s strategic settlement policy and its protracted military role is essentially \u201ca systemic de-Palestinization of the occupied territory including Jerusalem, intended to permanently change its demographic characteristics and enhance its Jewish component.\u201d\n\nFurthermore, Moussa drew attention to the de facto racial discriminatory practices in Israel, which include those in housing, criminal justice, detention, property expropriation, and house destruction.\n\nIn her conclusion, Moussa declared that without protecting justice and the rule of law for the Palestinian people, no peace, security, stability, or prosperity could be attained in the Middle East.',
                 "scr_lang": "en","trg_lang":"ar"}

    trans= translate(dummy_request)
    LOGGER.info("------->",trans)