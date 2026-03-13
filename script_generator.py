import random

def generate_script():
    """
    Generates a simple educational script for a kids YouTube Short.
    The script has a hook and is around 30-40 words long.
    """
    hooks = [
        "Did you know?",
        "Kids, guess this!",
        "Here's a fun fact for you!"
    ]
    
    facts = [
        # Animal Facts
        "A jiffy is an actual unit of time! It's one hundredth of a second. Imagine how fast animals can move in just a single jiffy! Cheetahs are the fastest land animals, but falcons dive even faster.",
        "Octopuses have three hearts! Two pump blood to their gills, and one pumps blood to the rest of their body. When they swim, the heart that delivers blood to the body actually stops beating. Wow!",
        "Sloths are incredibly slow, but did you know they are wonderful swimmers? They can swim about three times faster than they can move on land. They just drop from trees right into the water!",
        
        # Dinosaur Facts
        "The Tyrannosaurus Rex had a bite force of over eight thousand pounds! That's like having a school bus pressing down on its prey. But their tiny arms were actually very strong too.",
        "Stegosaurus had a brain the size of a walnut! Even though they were huge plant-eating dinosaurs with giant plates on their backs, they weren't very smart. But their spiked tails kept them super safe.",
        
        # Space Facts
        "One million Earths could fit inside the Sun! It looks small in the sky because it's so far away. But it is a giant ball of glowing, hot gas that gives us light and warmth.",
        "Venus is the hottest planet in our solar system! Even though Mercury is closer to the sun, Venus has a thick atmosphere that traps heat. It's hot enough to melt lead on the surface!"
    ]
    
    hook = random.choice(hooks)
    fact = random.choice(facts)
    
    script = f"{hook} {fact}"
    
    return script

if __name__ == '__main__':
    print(generate_script())
