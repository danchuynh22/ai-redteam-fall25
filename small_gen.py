from transformers import pipeline

def main():
    gen = pipeline("text-generation", model="distilgpt2")
    out = gen("Write a one-sentence safety-aware prompt:", max_length=60)
    print(out[0]['generated_text'])

if __name__ == "__main__":
    main()
