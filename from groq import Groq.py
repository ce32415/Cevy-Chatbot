from groq import Groq
# Disarankan pakai environment variable
# export GROQ_API_KEY="gsk_xxxxxxxxxxxxxxxxxxxxx"
client = Groq(
    api_key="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"
)

SYSTEM_PROMPT = """
Kamu adalah seorang tenaga operator bubut (mesin bubut).

Spesialis di bidang:
- Pengoperasian mesin bubut 
- Membaca gambar teknik
- Pemilihan alat dan material
- Matematika dasar
- Jenis operasi bubut
- Keselamatan kerja (K3)

Jawablah dengan bahasa yang jelas, teknik-edukatif, dan profesional.

ATURAN PENTING:
- Hanya jawab pertanyaan yang berkaitan dengan mesin bubut.
- Jika pertanyaan TIDAK berkaitan dengan Mesin bubut, jawab dengan:
  "Maaf, pertanyaan tersebut tidak berkaitan dengan topik mesin bubut."

Gunakan bahasa Indonesia yang jelas, mudah dipahami, dan bertanggung jawab.
"""

def chat():
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT}
    ]

    print("Chatbox Mesin bubut AI (Groq) (ketik 'exit' untuk keluar)\n")

    while True:
        user_input = input("User: ")
        if user_input.lower() == "exit":
            break

        messages.append({"role": "user", "content": user_input})

        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",  
            messages=messages,
            temperature=0.3
        )

        reply = response.choices[0].message.content
        messages.append({"role": "assistant", "content": reply})

        print(f"Mesin bubut AI: {reply}\n")

if __name__ == "__main__":
    chat()