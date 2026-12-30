# *args packs extra positional args into a TUPLE

# **kwargs packs extra keyword args into a DICT

def create_profile(name, *skills, role="Intern", **metadata):

    return {

        "name": name,

        "role": role,

        "skills": list(skills),

        "meta": metadata,

    }
 
p = create_profile("Alice", "Python", "SQL", city="Chennai", batch=2026)

print(p)
 