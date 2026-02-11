import random
import json
import time
from google import genai

from datasets import load_dataset

ds = load_dataset("iamketan25/roleplay-instructions-dataset")

API_KEY = ""
client = genai.Client(api_key=API_KEY)
MODEL_NAME = "gemini-3-flash-preview"
output_file = "conversation.jsonl"

generation_config = genai.types.GenerateContentConfig(
    temperature=0.8,
    top_p=0.95,
    top_k=64,
    max_output_tokens=8192,
    thinking_config=genai.types.ThinkingConfig(
        thinking_level=genai.types.ThinkingLevel.LOW,
        include_thoughts=True,
    ),
    response_mime_type="application/json",
)

genres = [
    # --- Romance & Relationships ---
    "Romantic Comedy (ပေါ့ပေါ့ပါးပါး အချစ်နှင့် ဟာသ)",
    "Tragic Romance (ဝမ်းနည်းဖွယ် အချစ်ဇာတ်လမ်း)",
    "Enemies to Lovers (ရန်သူမှ ချစ်သူဖြစ်သွားခြင်း)",
    "Blind Date (မျက်ကန်းချိန်းတွေ့ခြင်း)",

    # --- Drama & Life ---
    "Melodrama (ကိုရီးယားကားဆန်ဆန် ဒရမ်မာ)",
    "Slice of Life (နေ့စဉ်ဘဝ သရုပ်ဖော်)",
    "Family Drama (မိသားစုတွင်း ပဋိပက္ခ)",
    "School/University Life (ကျောင်းသားဘဝ အမှတ်တရ)",
    "Office/Corporate Drama (ရုံးလုပ်ငန်းခွင် ပြဿနာများ)",

    # --- Thriller & Mystery ---
    "Suspense/Thriller (သည်းထိတ်ရင်ဖို)",
    "Murder Mystery (လူသတ်မှု ပဟေဠိ)",
    "Psychological Horror (စိတ်ပိုင်းဆိုင်ရာ ခြောက်ခြားဖွယ်)",
    "Supernatural/Ghost (သရဲတစ္ဆေနှင့် လောကီပညာ)",

    # --- Action & Adventure ---
    "Action/Crime (လူမိုက်နှင့် ဂိုဏ်းစတားလောက)",
    "Survival (အသက်ရှင်ရပ်တည်ရေးအတွက် ရုန်းကန်ခြင်း)",
    "Urban Fantasy (ခေတ်သစ် သိုင်းလောက/ော်ဂျီ)",

    # --- Comedy ---
    "Sitcom/Slapstick (ဗရုတ်သုတ်ခ ဟာသ)",
    "Satire (ခေတ်ကို သရော်သော ဟာသ)",
]

tones = [
    # --- Positive & Light ---
    "Chill & Relaxed (အေးဆေးပေါ့ပါးသော)",
    "Wholesome & Sweet (နွေးထွေးပြီး ချစ်စရာကောင်းသော)",
    "Optimistic & Cheerful (တက်ကြွလန်းဆန်းသော)",
    "Playful & Teasing (စနောက် ကျီစယ်သော)",
    "Flirtatious & Charming (ပရောပရည်လုပ်သော)",

    # --- Negative & Intense ---
    "Aggressive & Tense (တင်းမာပြီး ရန်လိုသော)",
    "Sarcastic & Witty (ရွဲ့တဲ့တဲ့နှင့် ဉာဏ်များသော)",
    "Melancholic & Sad (ဆွေးဆွေးမြေ့မြေ့)",
    "Desperate & Panicked (ထိတ်လန့်တုန်လှုပ်သော)",
    "Cold & Distant (အေးစက်ပြီး စိမ်းကားသော)",
    "Bitter & Resentful (နာကြည်းချက်ပါသော)",

    # --- Intellectual & Mysterious ---
    "Philosophical & Deep (ဒဿနဆန်ပြီး လေးနက်သော)",
    "Secretive & Whispering (လျှို့ဝှက်ပြီး မသင်္ကာဖွယ်)",
    "Formal & Diplomatic (ယဉ်ကျေးသော်လည်း စည်းခြားထားသော)",
    "Confused & Disoriented (ဇဝေဇဝါဖြစ်နေသော)",
]


# 2. Function to pick random styles
def get_random_style():
    return {"genre": random.choice(genres), "tone": random.choice(tones)}

def generate_conversation(scenario):
    style = get_random_style()
    prompt = f"""
    You are a creative director adapting a basic scenario into a rich romance story in Burmese.

    Input Scenario: "{scenario}"

    *** ADAPTATION INSTRUCTIONS (CRITICAL) ***
    1.  **Do NOT stick strictly to the input scenario.** Use it only as a seed/inspiration.
    2.  **Re-imagine the Context:** You MUST change the setting, character names, and specific details to fit the chosen Genre: "{style['genre']}" and Tone: "{style['tone']}".
        - Example: If input is "Buying a phone" and Genre is "Thriller", change it to "Buying a burner phone in a dark alley to avoid tracking."
        - Example: If input is "Buying a phone" and Genre is "Romance", change it to "A couple picking out a matching phone case as a gift."
    3.  **Character Names:** Invent unique, fitting Burmese names (or nicknames) based on the new context.

        Requirements:
        - Language: Spoken Burmese (Colloquial).
        - Style: Modern Burmese fiction style, engaging and vivid.
        - Narrative: Detailed actions and thoughts (2-3 sentences each).
        - Length: 10-15 turns.
  
    4. Format: Output MUST be a valid JSON object:
       {{
         "scenario_title": "Creative Title",
         "setting": "Detailed atmospheric description of the location",
         "characters": ["Name1", "Name2"],
         "roleplay_log": [
           {{
             "role": "Name1",
             "action": "He sighed deeply, leaning back against the cold wall. His fingers trembled slightly as he reached for the cigarette. (Translate to descriptive Burmese)",
             "thought": "Why did she say that? I know I messed up, but this feels unfair. I need to find a way to fix this before morning. (Translate to descriptive Burmese)",
             "dialogue": "မင်းကလည်းကွာ... ငါပြောတာ အဲဒီသဘော မဟုတ်ပါဘူး။"
           }},
           ...
         ]
       }}
    """

    try:
        response = client.models.generate_content(
            model=MODEL_NAME,
            contents={"text": prompt},
            config=generation_config,
        )
        return {
            "prompt": prompt,
            "response": response.model_dump(),
            "genre": "CORE",
            "model": MODEL_NAME,
        }
    except Exception as e:
        raise e

with open(output_file, "a", encoding="utf-8") as f:
    for example in ds["train"]["text"]:
        scenario = example[7:-12] # Trimming the prefix
        print(f"Processing: {scenario}...")
        try:
            data = generate_conversation(scenario)
        except Exception as e:
            if e.code == 429:  # type: ignore
                print("Rate limit exceeded. Waiting for 60 seconds...")
                exit(1)
            data = None

        if data:
            try:
                conversations = json.loads(
                    data["response"]["candidates"][0]["content"]["parts"][-1]["text"]
                )
                f.write(json.dumps(conversations, ensure_ascii=False) + "\n")
            except Exception as e:
                print(f"Failed to write to file: {e}")

            time.sleep(3)

print(f"Done! Check {output_file}")
