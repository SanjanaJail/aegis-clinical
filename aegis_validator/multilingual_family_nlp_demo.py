""" Stage 9: Jargon-free multilingual family translator """
from typing import Dict
class MultilingualFamilyNLPDemo:
  """
     Here we translate the locked clinical reasoning states into empathetic, jargon-free
    updates for ICU families across multiple languages without raw alarm panic.
  """

  TEMPLATES = {
      "SAFE_STABLE": {
          "en": (
              "Update: Your loved one's latest lab tests are stable. Mild"
              " fluctuations after surgery are normal, and the ICU team is"
              " continuing routine monitoring."
          ),
          "hi": (
              "अपडेट: आपके प्रियजन की ताज़ा जांच रिपोर्ट स्थिर हैं। सर्जरी के"
              " बाद हल्का उतार-चढ़ाव सामान्य है, और आईसीयू टीम नियमित निगरानी कर"
              " रही है।"
          ),
          "mr": (
              "अपडेट: तुमच्या प्रियजनांचे ताजे तपासणी अहवाल स्थिर आहेत."
              " शस्त्रक्रियेनंतरचे सौम्य चढ-उतार सामान्य आहेत आणि आयसीयू टीम"
              " नियमित लक्ष ठेवून आहे."
          ),
          "de": (
              "Update: Die neuesten Laborwerte Ihres Angehörigen sind stabil."
              " Leichte Schwankungen nach einer Operation sind normal, und das"
              " Intensivteam führt die routinemäßige Überwachung weiter."
          ),
          "fr": (
              "Mise à jour : Les derniers résultats d'analyses de votre proche"
              " sont stables. De légères variations après une chirurgie sont"
              " normales, et l'équipe de réanimation poursuit la surveillance"
              " habituelle."
          ),
          "es": (
              "Actualización: Los últimos resultados de laboratorio de su ser"
              " querido son estables. Ligeras variaciones después de una"
              " cirugía son normales, y el equipo de la UCI continúa la"
              " monitorización rutinaria."
          ),
          "ko": (
              "업데이트: 환자분의 최신 검사 결과는 안정적입니다. 수술 후 경미한"
              " 변동은 정상이며, 중환자실 의료진은 일상적인 모니터링을 계속하고"
              " 있습니다."
          ),
          "zh": (
              "更新：您亲人的最新化验结果稳定。术后轻微波动属于正常现象，重症监护"
              "团队正在继续进行常规监测。"
          ),
      },
      "FRAGILE_TRANSIENT_SPIKE": {
          "en": (
              "Update: One routine blood marker showed a temporary rise,"
              " likely from normal recovery stress. Other organ checks remain"
              " steady, and doctors are monitoring closely before changing any"
              " treatment."
          ),
          "hi": (
              "अपडेट: एक नियमित रक्त जांच में अस्थायी बढ़ोतरी दिखी है, जो संभवतः"
              " रिकवरी के सामान्य तनाव के कारण है। बाकी अंगों की स्थिति स्थिर"
              " है और डॉक्टर उपचार बदलने से पहले करीबी निगरानी कर रहे हैं।"
          ),
          "mr": (
              "अपडेट: एका नियमित रक्त तपासणीत तात्पुरती वाढ दिसून आली आहे, जी"
              " बहुधा रिकव्हरीच्या सामान्य ताणामुळे आहे. इतर अवयवांची स्थिती"
              " स्थिर असून डॉक्टर उपचारात बदल करण्यापूर्वी बारकाईने लक्ष ठेवून"
              " आहेत."
          ),
          "de": (
              "Update: Ein Routine-Blutwert zeigte einen vorübergehenden Anstieg,"
              " wahrscheinlich durch die normale Belastung bei der Genesung."
              " Andere Organwerte bleiben stabil, und die Ärzte überwachen eng,"
              " bevor eine Behandlung geändert wird."
          ),
          "fr": (
              "Mise à jour : Un marqueur sanguin courant a montré une hausse"
              " temporaire, probablement liée au stress normal de la guérison."
              " Les autres contrôles d'organes restent stables, et les médecins"
              " surveillent de près avant de modifier un traitement."
          ),
          "es": (
              "Actualización: Un marcador sanguíneo rutinario mostró un aumento"
              " temporal, probablemente debido al estrés normal de la"
              " recuperación. Los demás controles de órganos permanecen"
              " estables, y los médicos vigilan de cerca antes de cambiar"
              " cualquier tratamiento."
          ),
          "ko": (
              "업데이트: 일상적인 혈액 지표 하나에서 일시적인 상승이 나타났으며,"
              " 이는 회복 과정의 정상적인 스트레스 때문일 가능성이 높습니다."
              " 다른 장기 수치는 안정적으로 유지되고 있으며, 의료진은 치료를"
              " 변경하기 전에 면밀히 관찰하고 있습니다."
          ),
          "zh": (
              "更新：一项常规血液指标出现暂时性升高，很可能是恢复过程中的正常应激"
              "反应。其他器官检查保持稳定，医生正在密切监测，暂未调整任何治疗。"
          ),
      },
      "ROBUST_DETERIORATION": {
          "en": (
              "Important Update: Recent blood trends show early signs of"
              " increased physical strain. The ICU team has been alerted early"
              " and is proactively adjusting supportive care right now."
          ),
          "hi": (
              "महत्वपूर्ण अपडेट: हाल की जांचों में शरीर पर बढ़ते दबाव के शुरुआती"
              " संकेत मिले हैं। आईसीयू टीम को समय से पहले सतर्क कर दिया गया है"
              " और वे तुरंत आवश्यक उपचार समायोजित कर रहे हैं।"
          ),
          "mr": (
              "महत्त्वाचे अपडेट: ताज्या तपासण्यांमध्ये शरीरावरील वाढत्या ताणाची"
              " प्राथमिक लक्षणे दिसली आहेत. आयसीयू टीमला वेळीच सतर्क केले असून ते"
              " तातडीने योग्य उपचार सुरू करत आहेत."
          ),
          "de": (
              "Wichtiges Update: Jüngste Blutverlaufswerte zeigen erste Anzeichen"
              " erhöhter körperlicher Belastung. Das Intensivteam wurde frühzeitig"
              " alarmiert und passt die unterstützende Behandlung gerade aktiv an."
          ),
          "fr": (
              "Mise à jour importante : Les tendances sanguines récentes montrent"
              " les premiers signes d'une tension physique accrue. L'équipe de"
              " réanimation a été alertée tôt et ajuste activement les soins de"
              " soutien dès maintenant."
          ),
          "es": (
              "Actualización importante: Las tendencias sanguíneas recientes"
              " muestran signos tempranos de mayor esfuerzo físico. El equipo de"
              " la UCI ha sido alertado a tiempo y está ajustando de forma"
              " proactiva los cuidados de apoyo en este momento."
          ),
          "ko": (
              "중요 업데이트: 최근 혈액 추세에서 신체적 부담 증가의 초기 징후가"
              " 나타났습니다. 중환자실 의료진은 조기에 경고를 받았으며 현재"
              " 적극적으로 보조 치료를 조정하고 있습니다."
          ),
          "zh": (
              "重要更新：近期血液趋势显示身体负担加重的早期迹象。重症监护团队已提前"
              "收到预警，目前正在积极调整支持性治疗。"
          ),
      },
  }

  SUPPORTED_LANGUAGES = {"en", "hi", "mr", "de", "fr", "es", "ko", "zh"}

  @classmethod
  def generate_family_summary(
      cls, dual_status: str, language: str = "en"
  ) -> Dict[str, str]:
    lang = (
        language.lower()
        if language.lower() in cls.SUPPORTED_LANGUAGES
        else "en"
    )
    status_block = cls.TEMPLATES.get(
        dual_status, cls.TEMPLATES["SAFE_STABLE"]
    )
    return {
        "language": lang.upper(),
        "clinical_state_lock": dual_status,
        "family_message": status_block[lang],
    }
