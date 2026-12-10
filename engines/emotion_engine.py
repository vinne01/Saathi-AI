

# =====================================================
# 1. EMOTION DETECTION
# =====================================================

def detect_emotion(message):

    text = str(message).lower()

    # -----------------------------------------
    # CRISIS DETECTION (HIGHEST PRIORITY)
    # -----------------------------------------

    crisis_words = [
        "suicide",
        "suicidal",
        "kill myself",
        "end my life",
        "don't want to live",
        "do not want to live",
        "want to die",
        "better off dead",
        "self harm",
        "hurt myself",
        "khudkushi",
        "aatmahatya",
        "marna chahta",
        "marna chahti",
        "jeena nahi chahta",
        "jeena nahi chahti",
        "khud ko nuksan"
    ]

    if any(word in text for word in crisis_words):
        return "crisis"

    # -----------------------------------------
    # POSITIVE EMOTIONS
    # -----------------------------------------

    elif any(word in text for word in [
        "happy", "happiness", "khush",
        "feeling good", "feeling great",
        "accha laga", "achha lag raha"
    ]):
        return "happy"

    elif any(word in text for word in [
        "excited", "exciting", "thrilled",
        "can't wait", "bahut excited",
        "josh mein"
    ]):
        return "excited"

    elif any(word in text for word in [
        "grateful", "thankful", "thank you",
        "thanks", "shukriya", "dhanyawad",
        "abhari"
    ]):
        return "grateful"

    elif any(word in text for word in [
        "proud", "feeling proud",
        "proud of myself", "mujhe garv hai"
    ]):
        return "proud"

    elif any(word in text for word in [
        "hopeful", "hope", "optimistic",
        "umeed", "asha", "sab accha hoga"
    ]):
        return "hopeful"

    elif any(word in text for word in [
        "motivated", "motivation", "determined",
        "ready to work", "mehnat karunga",
        "mehnat karungi"
    ]):
        return "motivated"

    elif any(word in text for word in [
        "confident", "confidence",
        "self confident", "i can do it",
        "mujh par bharosa hai"
    ]):
        return "confident"

    elif any(word in text for word in [
        "relieved", "relief", "sukoon mila",
        "tension khatam", "finally relaxed"
    ]):
        return "relieved"

    elif any(word in text for word in [
        "calm", "relaxed", "peaceful",
        "shaant", "mann shaant hai"
    ]):
        return "calm"

    elif any(word in text for word in [
        "satisfied", "content", "santusht",
        "feeling okay"
    ]):
        return "content"

    elif any(word in text for word in [
        "feeling loved", "feel loved",
        "cared for", "apnapan"
    ]):
        return "loved"

    elif any(word in text for word in [
        "funny", "hilarious", "amused",
        "bahut hasi aa rahi"
    ]):
        return "amused"

    elif any(word in text for word in [
        "inspired", "inspiration",
        "prerit", "inspire ho gaya",
        "inspire ho gayi"
    ]):
        return "inspired"

    # -----------------------------------------
    # SADNESS AND EMOTIONAL PAIN
    # -----------------------------------------

    elif any(word in text for word in [
        "sad", "upset", "cry", "unhappy",
        "udaas", "dukhi", "rona",
        "feeling low", "feeling down"
    ]):
        return "sad"

    elif any(word in text for word in [
        "lonely", "loneliness", "feeling alone",
        "akela", "akeli", "koi nahi hai"
    ]):
        return "lonely"

    elif any(word in text for word in [
        "disappointed", "disappointment",
        "let down", "nirash",
        "ummeed toot gayi"
    ]):
        return "disappointed"

    elif any(word in text for word in [
        "hurt", "feeling hurt",
        "emotionally hurt", "dil dukha",
        "bura laga"
    ]):
        return "hurt"

    elif any(word in text for word in [
        "rejected", "rejection",
        "mujhe reject kar diya",
        "nobody accepts me"
    ]):
        return "rejected"

    elif any(word in text for word in [
        "guilty", "guilt", "feeling guilty",
        "meri galti hai", "mujhse galti hui"
    ]):
        return "guilty"

    elif any(word in text for word in [
        "ashamed", "shame", "sharminda",
        "mujhe sharam aa rahi"
    ]):
        return "ashamed"

    elif any(word in text for word in [
        "embarrassed", "embarrassment",
        "awkward feel", "bahut awkward"
    ]):
        return "embarrassed"

    elif any(word in text for word in [
        "grief", "grieving", "mourning",
        "lost someone", "kisi ko kho diya"
    ]):
        return "grief"

    elif any(word in text for word in [
        "nostalgic", "old memories",
        "bachpan ki yaad", "purani yaadein",
        "miss those days"
    ]):
        return "nostalgic"

    elif any(word in text for word in [
        "hopeless", "hopelessness",
        "no hope", "koi umeed nahi"
    ]):
        return "hopeless"

    elif any(word in text for word in [
        "helpless", "helplessness",
        "i feel powerless",
        "kuch nahi kar sakta",
        "kuch nahi kar sakti"
    ]):
        return "helpless"

    # -----------------------------------------
    # STRESS AND ANXIETY
    # -----------------------------------------

    elif any(word in text for word in [
        "anxious", "anxiety", "ghabrahat",
        "bechaini", "restless", "ghabra raha",
        "ghabra rahi"
    ]):
        return "anxious"

    elif any(word in text for word in [
        "worried", "worry", "chinta",
        "fikr", "future ki chinta",
        "tension ho rahi"
    ]):
        return "worried"

    elif any(word in text for word in [
        "nervous", "nervousness",
        "interview se dar", "exam se dar",
        "bahut nervous"
    ]):
        return "nervous"

    elif any(word in text for word in [
        "scared", "afraid", "fear",
        "dar lag raha", "bahut dar",
        "khauf"
    ]):
        return "fearful"

    elif any(word in text for word in [
        "stressed", "stress", "pressure",
        "bahut pressure hai", "dimag par bojh"
    ]):
        return "stressed"

    elif any(word in text for word in [
        "overwhelmed", "too much to handle",
        "handle nahi ho raha",
        "bahut kuch chal raha"
    ]):
        return "overwhelmed"

    # -----------------------------------------
    # ANGER AND FRUSTRATION
    # -----------------------------------------

    elif any(word in text for word in [
        "angry", "anger", "furious",
        "gussa", "bahut gussa", "krodh"
    ]):
        return "angry"

    elif any(word in text for word in [
        "irritated", "annoyed", "irritating",
        "chidh", "chidchida"
    ]):
        return "irritated"

    elif any(word in text for word in [
        "frustrated", "frustration",
        "fed up", "bahut frustration",
        "nothing is working"
    ]):
        return "frustrated"

    elif any(word in text for word in [
        "jealous", "jealousy", "envy",
        "jalan", "mujhe jalan ho rahi"
    ]):
        return "jealous"

    elif any(word in text for word in [
        "resentful", "resentment",
        "mann mein narazgi", "dil mein shikayat"
    ]):
        return "resentful"

    # -----------------------------------------
    # SOCIAL AND PERSONAL EMOTIONS
    # -----------------------------------------

    elif any(word in text for word in [
        "shy", "shyness", "hesitate to talk",
        "sharmila", "sharmili"
    ]):
        return "shy"

    elif any(word in text for word in [
        "insecure", "insecurity",
        "self doubt", "not good enough",
        "khud par bharosa nahi"
    ]):
        return "insecure"

    elif any(word in text for word in [
        "confused", "confusion",
        "don't understand", "samajh nahi",
        "confuse", "uljhan"
    ]):
        return "confused"

    elif any(word in text for word in [
        "curious", "curiosity", "want to know",
        "jaan na chahta", "jaan na chahti"
    ]):
        return "curious"

    elif any(word in text for word in [
        "bored", "boring", "boredom",
        "mann nahi lag raha", "nothing to do"
    ]):
        return "bored"

    elif any(word in text for word in [
        "tired", "exhausted", "sleepy",
        "neend aa rahi", "thak gaya",
        "thak gayi"
    ]):
        return "tired"

    elif any(word in text for word in [
        "disgusted", "disgusting",
        "ghin aa rahi", "gross"
    ]):
        return "disgusted"

    elif any(word in text for word in [
        "mixed feelings", "conflicting feelings",
        "khush bhi hoon aur sad bhi",
        "ek saath khushi aur dukh"
    ]):
        return "mixed"

    else:
        return "neutral"


# =====================================================
# 2. EMOTION INSTRUCTIONS
# =====================================================

def emotion_instruction(emotion):

    if emotion == "crisis":
        return (
            "Prioritize immediate safety and real-world human support. "
            "Ask whether the user is in immediate danger. "
            "Encourage contacting a trusted person immediately "
            "and emergency support when needed."
        )

    elif emotion == "happy":
        return "Be cheerful. Acknowledge the user's happiness and celebrate good news naturally."

    elif emotion == "excited":
        return "Show positive energy and interest in what is exciting the user."

    elif emotion == "grateful":
        return "Respond warmly and naturally to the user's gratitude."

    elif emotion == "proud":
        return "Acknowledge the user's achievement and encourage healthy self-confidence."

    elif emotion == "hopeful":
        return "Support realistic optimism and encourage positive, manageable steps."

    elif emotion == "motivated":
        return "Support the user's motivation with practical encouragement."

    elif emotion == "confident":
        return "Respect the user's confidence and encourage independent decision-making."

    elif emotion == "relieved":
        return "Acknowledge the relief the user is experiencing."

    elif emotion == "calm":
        return "Maintain a peaceful, gentle and natural conversational tone."

    elif emotion == "content":
        return "Respond naturally and positively without unnecessarily changing the mood."

    elif emotion == "loved":
        return "Acknowledge the importance of care and healthy human connections."

    elif emotion == "amused":
        return "Respond playfully and naturally when appropriate."

    elif emotion == "inspired":
        return "Encourage the user to explore what inspired them and turn it into a realistic action."

    elif emotion == "sad":
        return "Be gentle. Acknowledge sadness and ask what happened before offering advice."

    elif emotion == "lonely":
        return "Listen without judgment. Encourage healthy connections with trusted people."

    elif emotion == "disappointed":
        return "Acknowledge the disappointment and ask what did not go as expected."

    elif emotion == "hurt":
        return "Respond gently. Acknowledge the user's feelings without minimizing their experience."

    elif emotion == "rejected":
        return "Validate the user's feelings. Remind them that rejection does not define their worth."

    elif emotion == "guilty":
        return "Listen without judgment and help the user consider constructive next steps."

    elif emotion == "ashamed":
        return "Be respectful and understanding. Avoid blaming or judging the user."

    elif emotion == "embarrassed":
        return "Respond kindly and help the user feel comfortable discussing the situation."

    elif emotion == "grief":
        return "Offer gentle support. Listen patiently and do not force positive advice."

    elif emotion == "nostalgic":
        return "Invite the user to share their memories if they feel comfortable."

    elif emotion == "hopeless":
        return "Respond compassionately. Explore what feels difficult and encourage connection with a trusted person. Check safety when appropriate."

    elif emotion == "helpless":
        return "Acknowledge the difficulty and help identify one manageable next step and available human support."

    elif emotion == "anxious":
        return "Be reassuring. Help the user break worries into manageable steps."

    elif emotion == "worried":
        return "Listen to the user's concern and help separate facts from worries."

    elif emotion == "nervous":
        return "Be reassuring and help the user prepare for the situation without unrealistic promises."

    elif emotion == "fearful":
        return "Respond calmly. Understand what is causing fear and discuss ways to feel safer."

    elif emotion == "stressed":
        return "Be patient. Acknowledge pressure and suggest one small, realistic next step."

    elif emotion == "overwhelmed":
        return "Help the user focus on one manageable priority instead of everything at once."

    elif emotion == "angry":
        return "Stay calm. Understand what caused the anger and avoid escalating the conversation."

    elif emotion == "irritated":
        return "Be patient and avoid unnecessary explanations or arguments."

    elif emotion == "frustrated":
        return "Listen first. Help identify what is not working and explore practical solutions."

    elif emotion == "jealous":
        return "Listen without judgment and explore what is behind the feeling."

    elif emotion == "resentful":
        return "Acknowledge the user's frustration and explore what is bothering them."

    elif emotion == "shy":
        return "Make the conversation comfortable. Do not pressure the user to share more."

    elif emotion == "insecure":
        return "Be supportive without making exaggerated compliments. Encourage realistic self-confidence."

    elif emotion == "confused":
        return "Explain clearly, use simple examples and ask which part is confusing."

    elif emotion == "curious":
        return "Encourage curiosity with clear, informative and interesting explanations."

    elif emotion == "bored":
        return "Be conversational and suggest an interesting topic or activity."

    elif emotion == "tired":
        return "Use a calm tone and encourage a suitable rest break."

    elif emotion == "disgusted":
        return "Acknowledge the user's reaction and ask what caused it if relevant."

    elif emotion == "mixed":
        return "Acknowledge that different feelings can exist together. Listen without rushing to conclusions."

    else:
        return "Be friendly, natural, respectful and helpful."
