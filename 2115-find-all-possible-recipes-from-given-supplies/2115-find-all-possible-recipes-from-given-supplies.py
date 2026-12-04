from collections import defaultdict, deque

class Solution:
    def findAllRecipes(
        self,
        recipes: list[str],
        ingredients: list[list[str]],
        supplies: list[str]
    ) -> list[str]:
        needed_for = defaultdict(list)
        missing = {}

        for recipe, items in zip(recipes, ingredients):
            missing[recipe] = len(items)
            for item in items:
                needed_for[item].append(recipe)

        available = deque(supplies)
        result = []

        while available:
            item = available.popleft()

            for recipe in needed_for[item]:
                missing[recipe] -= 1

                if missing[recipe] == 0:
                    result.append(recipe)
                    available.append(recipe)

        return result