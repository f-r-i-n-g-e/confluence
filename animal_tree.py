"""Animal classification decision tree"""

from question import Question, Answer

"""
Create your own decision tree by defining a root question and all questions and answer from it.

Start with the leaves of the tree using:

    name_of_answer = Answer(
       title="Human",
       body_text="Bipedal mammals with advanced cognitive abilities",
       filename="images/human.jpg"
     )

The define the questions that like those answers, using

    name_of_question = Question(
       title="Leg Count",  
       question_text="How many legs?",
       answers={
           "Two legs": mammal_two_legs,
           "Four legs": four_leg_question
       }
     )
 The answers dictionary can have either answer or question nodes in.

 Build up the questions ans answers until you have the whole tree defined. Then export it into main.py
"""

# Mammal branch - Three levels
mammal_two_legs = Answer(
    title="Human",
    body_text="Bipedal mammals with advanced cognitive abilities",
    filename="images/human.jpg"
)

mammal_four_legs_small = Answer(
    title="Rabbit",
    body_text="Small furry mammals known for hopping abilities",
    filename="images/rabbit.jpg"
)

mammal_four_legs_large = Answer(
    title="Lion",
    body_text="Large carnivorous mammals, apex predators of African savannas",
    filename="images/lion.jpg"
)

four_leg_question = Question(
        title="Size",
        question_text="Large or small?",
        answers={
            "Small": mammal_four_legs_small,
            "Large": mammal_four_legs_large
        }
    )

mammal_legs_question = Question(
    title="Leg Count",
    question_text="How many legs?",
    answers={
        "Two legs": mammal_two_legs,
        "Four legs": four_leg_question
    }
)


# Reptile branch - Three levels
reptile_snake = Answer(
    title="Python Snake",
    body_text="Legless reptiles that are non-venomous constrictors",
    filename="images/python_snake.jpg"
)

reptile_lizard = Answer(
    title="Gecko",
    body_text="Small lizards with adhesive toe pads for climbing",
    filename="images/gecko.jpg"
)

reptile_scaled_skin_legs=Question(
            title="Leg Count",
            question_text="Has legs?",
            answers={
                "No legs": reptile_snake,
                "Has legs": reptile_lizard
            }
)

reptile_turtle = Answer(
    title="Tortoise",
    body_text="Reptiles with protective shells, slow-moving herbivores",
    filename="images/tortoise.jpg"
)

reptile_scaled_skin = Question(
    title="Skin Type",
    question_text="Has scaled skin?",
    answers={
        "Yes": reptile_scaled_skin_legs,
        "No": reptile_turtle
        }
)

reptile_type_question = Question(
    title="Reptile Type",
    question_text="What type of reptile?",
    answers={
        "Scaled": reptile_scaled_skin,
        "Shelled": reptile_turtle
    }
)


# Insect branch - Three levels
insect_flying = Answer(
    title="Butterfly",
    body_text="Flying insects with colorful wings and proboscis for feeding",
    filename="images/butterfly.jpg"
)

insect_swimming = Answer(
    title="Dragonfly",
    body_text="Flying insects with excellent vision and acrobatic flight",
    filename="images/dragonfly.jpg"
)

insect_aerial = Question(
    title="Flight Type",
    question_text="Aerial or terrestrial?",
    answers={
        "Aerial": Question(
            title="Wing Type",
            question_text="Wing type?",
            answers={
                "Butterfly wings": insect_flying,
                "Dragonfly wings": insect_swimming
            }
        )
    }
)

insect_walking = Answer(
    title="Ant",
    body_text="Terrestrial insects living in organized colonies with complex social structures",
    filename="images/ant.jpg"
)

insect_movement_question = Question(
    title="Movement Type",
    question_text="Primary movement?",
    answers={
        "Flying": insect_aerial,
        "Walking": insect_walking
    }
)


# Root question
animal_classification_tree = Question(
    title="Animal Classification",
    question_text="What sort of animal?",
    answers={
        "Mammal": mammal_legs_question,
        "Reptile": reptile_type_question,
        "Insect": insect_movement_question
    }
)
