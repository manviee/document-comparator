print("program running")
from app.core.comparator import compare_documents

def main():
    text_a=input("Enter Document A:\n")
    text_b=input("Enter Document B:\n")

    result=compare_documents(text_a, text_b)

    for key, value in result.items():
        print(f"\n--- {key.upper()} ---")
        print(value)

if __name__=="__main__":
    main()