from recipes import MinecraftRecipeLookup
import json


lookup = MinecraftRecipeLookup("1.19.2")

# Example 1: Crafting table - you have 3 planks, need 4
print("="*60)
print("Example 1: Crafting Table")
print("="*60)

# Finds a recipe if it exists
recipes = lookup.get_recipes_for_item("crafting_table")

# If recipe has been found
if recipes:
    recipe = recipes[0] # Only the first element matters

    requirements = lookup.get_recipe_requirements(recipe) # Get clear cut requirements
    print(f"Requirements: {requirements}")
    
    # You've collected 3 oak planks but need 4
    collected = {"oak_planks": 3}
    completion = lookup.get_recipe_completion(recipe, collected)
    print(f"\nCompletion Status:")
    print(json.dumps(completion, indent=2))

# # Example 2: Crafting table - fully collected
# print("\n" + "="*60)
# print("Example 2: Crafting Table (Fully Collected)")
# print("="*60)
# if recipes:
#     recipe = recipes[0]
#     # You've collected all 4 planks
#     collected = {"oak_planks": 4}
#     completion = lookup.get_recipe_completion(recipe, collected)
#     print(f"Completion: {completion['completion_percent']}%")
#     print(f"Status: {completion['status']}")

# # Example 3: Diamond sword - partial collection
# print("\n" + "="*60)
# print("Example 3: Diamond Sword")
# print("="*60)
# recipes = lookup.get_recipes_for_item("diamond_sword")
# if recipes:
#     recipe = recipes[0]
#     requirements = lookup.get_recipe_requirements(recipe)
#     print(f"Requirements: {requirements}")
    
#     # Partial collection
#     collected = {"diamond": 2, "stick": 1}
#     completion = lookup.get_recipe_completion(recipe, collected)
#     print(f"\nCompletion Status:")
#     print(json.dumps(completion, indent=2))
# else:
#     print("No recipes found for diamond_sword")