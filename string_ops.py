def reverse_str(s: str) -> str:
    return{ "original": s, "reversed_text": s[::-1]} 
def to_upper(s: str) -> str:
    return { "original": s, "uppercased":s.upper()}
def remove_vowels(s: str) -> str:
    new_s=""
    for char in s:
        if char !="u" and char !="a" and char !="e" and char !="i" and char !="o":
            new_s+=char
    return{ "original": s, "without_vowels": new_s }

def remove_every_third(s: str) -> tuple[str, list[int], list[str]]:
    return (s,[i for i in range(len(s)) if i%3==0],[s[i] for i in range(len(s)) if (i+1)%3!=0])
def letter_counts_map(s: str) -> dict[str, int]:
    dict1= {} 
    for c in s:
        if c in dict1:
            dict1[c]+=1
        else:
            dict1[c]=1
            
    return dict1
