from hf import gen_response

def run_activity():
    print("Zero-shot , one-shot and few-shot learning")
    category = input("Enter the category(animal, food , city): ").strip()
    item = input(f"Enter a specific {category} to classify:  ").strip()

    if not category or not item:
        print("Please provide both fields above.")
        return
    
    zero_shot = f"Is {item} a {category}? Answer with yes or no."
    print("\n ----------------Zero shot learning----------------")
    print(f"Respone: {gen_response(zero_shot , temperature=0.3, max_tokens=1024)}")

    one_shot = f"""Example: 
Category: fruit
Item : apple
Answer: Yes, apple is a fruit.


Now you try:
Category: {category}
Item: {item}
Answer:"""
    
    print("\n ----------------One shot learning----------------")
    print(f"Response : {gen_response(one_shot, temperature=0.3, max_tokens=1024)}")


    few_shot = f"""Example 1:
Category: fruit
Item : apple
Answer: Yes, apple is a fruit.

Now you try:
Category: {category}
Item: {item}
Answer:"""
    print("\n ----------------Few shot learning----------------")
    print(f"Response : {gen_response(few_shot, temperature=0.3, max_tokens=1024)}")

    creative_prompt = f"""Write a one-sentence story about the given word.


Example 1: Moon
Story: The moon winked at the lovers as they shared their first kiss.

Word: {item}
Story:"""
    print("\n ----------------Creative Few shot example----------------")
    print(f"Response : {gen_response(creative_prompt, temperature = 0.8 , max_tokens=1024)}")


    print("\n ----------------REFLECTION QUESTIONS----------------")
    print("1. How did the model's response differ between zero-shot, one-shot, and few-shot learning?")
    print("2. Which approach gave the most helpful response?")
    print("3. How did the examples influence the model's output?")

if __name__ == "__main__":
    run_activity()
