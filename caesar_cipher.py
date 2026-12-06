def encrypt(text, key):
    encrypted_text = ""
    for char in text:
        if char.isalpha():
            # Check if the character is a letter
            # Encrypt using the corresponding key
            encrypted_char = chr((ord(char) + key - ord('a')) % 26 + ord('a')) if char.islower() else chr((ord(char) + key - ord('A')) % 26 + ord('A'))
            encrypted_text += encrypted_char
        else:
            # Keep non-alphabetic characters unchanged
            encrypted_text += char
    return encrypted_text

# Example usage
original_text = "Embrace the challenge of learning a new skill. Select something that intrigues you, whether it's coding, painting, or playing an instrument. Begin by breaking down the task into smaller, manageable steps. Dedicate focused time each day to practice and explore. Embrace mistakes as opportunities to grow. Seek guidance from online resources, communities, or mentors. Track your progress and celebrate small victories. Embracing the learning process with patience and persistence will not only enrich your life with a new skill but also cultivate resilience and a sense of accomplishment. Take the first step today, and watch your potential unfold."
encryption_key = 3
encrypted_result = encrypt(original_text, encryption_key)

print(f"Original Text: {original_text}")
print(f"Encrypted Result: {encrypted_result}")
