# Python automatically determines the type of variable.

model_name = "GPT";
model_parameters = 1000000;
learning_rate = 0.001;
is_training = True;
print(model_name,model_parameters,learning_rate,is_training);
print(type(model_name), type(model_parameters), type(learning_rate), type(is_training));


# -------------------- Lists in Python ----------------------------
# Python lists can also contain different data types:
tokens = ["I", "am","learning","GPT"]
print(tokens[0])
print(tokens[2])
print(tokens[-1])

tokens.append("Transformer")

print(len(tokens))
print(tokens)

# Slicing
print(tokens[0:2])

# ----------------- Dictionaries --------------------
# A dictionary stores key value pairs
token_ids = {
    "I": 12,
    "am": 45,
    "learning" : 87,
    "GPT": 102 
}
token_ids["Transformer"] = 103
token_ids["GPT"] = 200
print(token_ids["learning"]);

# Check whether a key exists
if "GPT" in token_ids:
    print("Token exists")

# Iterate through dictionary
for word, token_id in token_ids.items():
    print(word, token_id)


# --------------------- Python Functions -----------------------
def greet(name):
    print("Hello", name)

greet("GPT")
greet("Python")


def get_token_id(word):
    for key, value in token_ids.items():
        if word in key:
            return value

print(get_token_id("GPTS"))


def get_word(token_id):
    for word, value in token_ids.items():
        if value == token_id:
            return word
    return None


print(get_word(12))  
print(get_word(45))   
print(get_word(999))  


def encode(sentence):
    words = sentence.split()
    res = []
    for key in words:
        if key in token_ids:
         res.append(token_ids[key])
    return res

print(encode("I am learning GPT"))

def decode(token_list):
    words = []
    for token_id in token_list:
        word = token_ids.get(token_id)

        if word is None:
            raise ValueError(f"Unkown token ID: {token_id}")
        words.append(word)
    return " ".join(words)

print(decode([12, 45, 87, 200]))