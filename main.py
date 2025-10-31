from Evil_Inheritance import *

# rock = Evil_Object(id="Evil Rock", level = 8)
# rock.Evil_display()

# Unhappy_Rock = Evil_Entity(name="Phillsack", power="Discus", id = rock.id, level= rock.level)

# Unhappy_Rock.Evil_announce()




input_object = [] # initialise outside of loop
input_entity = [] # initialise outside of loop

while True:

    prompt = input("q to quit, c to create evil object, p to print evil objects: ").lower()
    print("\n")
    match prompt:
        case "q":
            del input_object
            del input_entity
            break
        case "c": 
            
            prompt2 = input("Create evil object or entity? (o/e): ").lower()
            print("\n")
            if prompt2 not in ["o", "e"]:
                print("Invalid choice.\n")
                continue
            match prompt2:
                
                case "e":
                    
                    prompt3 = input("Use existing evil object as base? (y/n): ").lower()
                    print("\n")
                    if prompt3 not in ["y", "n"]:
                        print("nuuh uh.\n")
                        continue
                    elif prompt3 == "y" and (not input_object or len(input_object) == 0):
                        print("Gotta get an Evil Object\n")
                        continue
                    match prompt3:
                        case "y":
                            for item in input_object:
                                item.Evil_display()
                            prompt4 = str(input("Which evil object Id?: "))
                            print("\n")
                            for item in input_object:
                                if item.id == prompt4:
                                    target_entity = Evil_Entity(
                                    name = input("Define an evil entity name: "),
                                    power = input("Define its evil power: "),
                                    id = item.id,
                                    level = item.level + int(input("Define its level: "))
                                    )
                                    input_entity.append(target_entity)
                                    print("\n")
                        case "n":
                            target_entity = Evil_Entity(
                                name = input("Define an evil entity name: "),
                                power = input("Define its evil power: "),
                                id = input("Define an evil entity id: "),
                                level = int(input("Define its level: "))
                            )
                            input_entity.append(target_entity)
                            print("\n")
                            
                case "o":
                    target_object = Evil_Object(
                        id = input("Define an evil object: "), 
                        level = int(input("Define its level: "))
                        )
                    input_object.append(target_object)
                    print("\n")
        case "p":
            prompt5 = input("Show Objects or Entities? (o/e): ").lower()
            if prompt5 not in ["o", "e"]:
                print("Hell naw\n")
                continue
            match prompt5:
                case "o":
                    if (not input_object or len(input_object) == 0):
                        print("No evil objects created yet brah.\n")
                    else:
                        for item in input_object:
                            item.Evil_display()
                    print("\n")
                case "e":
                    if (not input_entity or len(input_entity) == 0):
                        print("No evil entities created yet brah.\n")
                    else:
                        for item in input_entity:
                            item.Evil_announce()
                    print("\n")
        case _:
            print("nuh uh\n")
            

