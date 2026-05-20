```mermaid
classDiagram
    direction LR

    %% ============================
    %% USERS / GROUPS / MEMBERSHIPS
    %% ============================

    class User {
        +int id
        +string name
        --
        +join_group(group)
        +leave_group(group)
    }

    class Group {
        +int id
        +string name
        +bool is_private
        --
        +add_member(user)
        +remove_member(user)
        +create_list(name)
    }

    class Membership {
        +int id
        +int user_id
        +int group_id
        +string role
        +string joined_at
        --
        +promote()
        +demote()
    }

    User "1" -- "*" Membership : memberships
    Group "1" -- "*" Membership : memberships


    %% ============================
    %% RECIPES & INGREDIENTS
    %% ============================

    class Ingredient {
        +int id
        +string name
        +string unit
    }

    class Recipe {
        +int id
        +string name
        --
        +add_ingredient(ingredient, qty)
        +remove_ingredient(ingredient)
    }

    class RecipeIngredient {
        +int id
        +float quantity
        --
        +scale(factor)
    }

    Recipe "1" -- "*" RecipeIngredient : contains
    Ingredient "1" -- "*" RecipeIngredient : used_in


    %% ============================
    %% SHOPPING LISTS
    %% ============================

    class ShoppingList {
        +int id
        +string name
        +int group_id
        --
        +add_item(ingredient, qty)
        +add_recipe(recipe, people)
        +mark_done()
    }

    class ShoppingListItem {
        +int id
        +float quantity
        +enum status  %% pending / to_buy / checked / bought
        --
        +check()
        +mark_bought()
    }

    Group "1" -- "*" ShoppingList : owns
    ShoppingList "1" -- "*" ShoppingListItem : items
    Ingredient "1" -- "*" ShoppingListItem : ingredient


    %% ============================
    %% SUGGESTIONS & VOTES
    %% ============================

    class Suggestion {
        +int id
        +int list_id
        +int proposed_by
        +float quantity
        +enum status  %% pending / accepted / rejected / applied
        --
        +evaluate_votes()
        +apply()
    }

    class SuggestionVote {
        +int id
        +bool vote
    }

    ShoppingList "1" -- "*" Suggestion : suggestions
    User "1" -- "*" Suggestion : proposes
    Suggestion "1" -- "*" SuggestionVote : votes
    User "1" -- "*" SuggestionVote : votes_by

```