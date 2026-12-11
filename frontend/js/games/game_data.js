
"use strict";

const GAME_DATA = {

    "colour-find": {

        easy: [
            ["Find the red colour", "Red", "Blue", "Green"],
            ["Find the yellow colour", "Yellow", "Pink", "Black"],
            ["Find the blue colour", "Blue", "Orange", "Red"]
        ],

        medium: [
            ["What colour is grass?", "Green", "Red", "Pink", "Black"],
            ["What colour is a ripe banana?", "Yellow", "Blue", "Purple", "Black"],
            ["What colour is milk?", "White", "Green", "Orange", "Blue"]
        ],

        hard: [
            ["Red and yellow paint make which colour?", "Orange", "Green", "Blue", "White"],
            ["Blue and yellow paint make which colour?", "Green", "Red", "Pink", "Black"],
            ["Red and blue paint usually make?", "Purple", "Yellow", "Green", "White"]
        ]
    },

    "animal-discovery": {

        easy: [
            ["Find the elephant", "Elephant", "Dog", "Cat"],
            ["Find the lion", "Lion", "Cow", "Rabbit"],
            ["Find the tiger", "Tiger", "Horse", "Dog"]
        ],

        medium: [
            ["Which animal says moo?", "Cow", "Dog", "Lion", "Cat"],
            ["Which animal barks?", "Dog", "Cow", "Horse", "Rabbit"],
            ["Which animal meows?", "Cat", "Elephant", "Lion", "Tiger"]
        ],

        hard: [
            ["Which animal has a long trunk?", "Elephant", "Cat", "Dog", "Rabbit"],
            ["Which animal has black stripes?", "Tiger", "Lion", "Cow", "Horse"],
            ["Which animal has a very long neck?", "Giraffe", "Dog", "Cat", "Rabbit"]
        ]
    },

    "fruit-finder": {

        easy: [
            ["Find the banana", "Banana", "Apple", "Orange"],
            ["Find the mango", "Mango", "Grapes", "Apple"],
            ["Find the watermelon", "Watermelon", "Banana", "Orange"]
        ],

        medium: [
            ["Which fruit is usually long and yellow?", "Banana", "Apple", "Grapes", "Guava"],
            ["Which fruit grows in bunches?", "Grapes", "Mango", "Apple", "Watermelon"],
            ["Which fruit has a thick green rind and red flesh?", "Watermelon", "Banana", "Orange", "Apple"]
        ],

        hard: [
            ["Which fruit has a crown of spiky leaves?", "Pineapple", "Banana", "Apple", "Grapes"],
            ["Which fruit has small seeds on its outside?", "Strawberry", "Mango", "Banana", "Orange"],
            ["Which fruit often has many black seeds in its centre?", "Papaya", "Banana", "Apple", "Grapes"]
        ]
    },

    "vegetable-hunt": {

        easy: [
            ["Find the carrot", "Carrot", "Potato", "Onion"],
            ["Find the potato", "Potato", "Carrot", "Cabbage"],
            ["Find the onion", "Onion", "Tomato", "Carrot"]
        ],

        medium: [
            ["Which vegetable is usually orange?", "Carrot", "Cabbage", "Peas", "Cucumber"],
            ["Which vegetable has many green leaves?", "Cabbage", "Potato", "Carrot", "Onion"],
            ["Which vegetable has layers?", "Onion", "Carrot", "Potato", "Peas"]
        ],

        hard: [
            ["Which vegetable is a root?", "Carrot", "Cabbage", "Peas", "Cucumber"],
            ["Which vegetable is a tuber?", "Potato", "Cabbage", "Spinach", "Peas"],
            ["Which vegetable is eaten mainly for its leaves?", "Spinach", "Carrot", "Potato", "Onion"]
        ]
    },

    "shape-world": {

        easy: [
            ["Find the circle", "Circle", "Square", "Triangle"],
            ["Find the triangle", "Triangle", "Circle", "Rectangle"],
            ["Find the square", "Square", "Circle", "Triangle"]
        ],

        medium: [
            ["What shape is a round coin?", "Circle", "Square", "Triangle", "Rectangle"],
            ["What shape is a typical door?", "Rectangle", "Circle", "Triangle", "Oval"],
            ["Which shape has three sides?", "Triangle", "Square", "Circle", "Rectangle"]
        ],

        hard: [
            ["Circle, square, circle, square. What comes next?", "Circle", "Triangle", "Rectangle", "Square"],
            ["Which shape has four equal sides and four right angles?", "Square", "Circle", "Triangle", "Oval"],
            ["Triangle, circle, triangle, circle. What comes next?", "Triangle", "Square", "Circle", "Rectangle"]
        ]
    },

    "alphabet-adventure": {

        easy: [
            ["Find the letter A", "A", "B", "C"],
            ["Find the letter D", "D", "F", "G"],
            ["Find the letter M", "M", "N", "P"]
        ],

        medium: [
            ["Which word begins with A?", "Apple", "Ball", "Cat", "Dog"],
            ["Which word begins with B?", "Ball", "Apple", "Cat", "Fish"],
            ["Which word begins with C?", "Cat", "Dog", "Ball", "Apple"]
        ],

        hard: [
            ["Complete the word C _ T", "A", "E", "I", "U"],
            ["Complete the word D _ G", "O", "A", "E", "I"],
            ["Complete the word S _ N", "U", "A", "E", "I"]
        ]
    },

    "odd-one-out": {

        easy: [
            ["Find the different item", "Banana", "Apple", "Apple", "Apple"],
            ["Find the different colour", "Blue", "Red", "Red", "Red"],
            ["Find the different shape", "Triangle", "Circle", "Circle", "Circle"]
        ],

        medium: [
            ["Which is not a fruit?", "Carrot", "Apple", "Mango", "Banana"],
            ["Which is not an animal?", "Chair", "Dog", "Cat", "Cow"],
            ["Which is not a vegetable?", "Mango", "Carrot", "Potato", "Onion"]
        ],

        hard: [
            ["Which does not belong in a classroom?", "Refrigerator", "Pencil", "Notebook", "Blackboard"],
            ["Which is not used for personal hygiene?", "Football", "Soap", "Toothbrush", "Toothpaste"],
            ["Which is not a means of transport?", "Table", "Bus", "Car", "Train"]
        ]
    },

    "virtual-supermarket": {

        easy: [
            ["Find a fruit to buy", "Apple", "Soap", "Pencil"],
            ["Find something used to brush teeth", "Toothbrush", "Ball", "Apple"],
            ["Find something to drink", "Milk", "Chair", "Book"]
        ],

        medium: [
            ["An apple costs ₹10. How much should you pay?", "₹10", "₹20", "₹30", "₹5"],
            ["Milk costs ₹25. How much should you pay?", "₹25", "₹10", "₹5", "₹50"],
            ["A pencil costs ₹5. How much do two pencils cost?", "₹10", "₹5", "₹15", "₹20"]
        ],

        hard: [
            ["You have ₹50. You spend ₹20. How much remains?", "₹30", "₹20", "₹10", "₹50"],
            ["Milk costs ₹25 and bread costs ₹20. Total cost?", "₹45", "₹30", "₹50", "₹35"],
            ["You pay ₹100 for an item costing ₹60. Change?", "₹40", "₹60", "₹20", "₹50"]
        ]
    },

    "road-safety": {

        easy: [
            ["Which traffic light means stop?", "Red", "Green", "Blue"],
            ["Where should pedestrians walk?", "Footpath", "Middle of road", "Traffic lane"],
            ["Where should you cross the road?", "Pedestrian crossing", "Anywhere", "Between moving vehicles"]
        ],

        medium: [
            ["What should you do before crossing?", "Stop and check traffic", "Run immediately", "Close your eyes", "Look at your phone"],
            ["What should you wear in a car?", "Seat belt", "School badge", "Scarf", "Watch"],
            ["Who can help you cross a busy road?", "Trusted adult", "Nobody", "Pet", "Toy"]
        ],

        hard: [
            ["A vehicle has not stopped at the crossing. What should you do?", "Wait safely", "Cross quickly", "Run", "Ignore the vehicle"],
            ["You cannot see clearly across the road. What should you do?", "Ask a trusted adult for help", "Cross immediately", "Guess", "Follow a moving vehicle"],
            ["Where should you wait for a bus?", "Safe bus stop", "Middle of road", "Traffic lane", "Behind moving vehicles"]
        ]
    },

    "daily-routine": {

        easy: [
            ["What do you do after waking up?", "Get ready", "Go to sleep again", "Pack dinner"],
            ["What do you eat in the morning?", "Breakfast", "Dinner", "Midnight snack"],
            ["What do you do at bedtime?", "Go to sleep", "Go to school", "Eat breakfast"]
        ],

        medium: [
            ["What should you do before eating?", "Wash hands", "Wear shoes", "Pack books", "Turn on TV"],
            ["What should you prepare before school?", "School bag", "Dinner plate", "Pillow", "Blanket"],
            ["What should you do after using the toilet?", "Wash hands", "Eat immediately", "Go outside", "Play with toys"]
        ],

        hard: [
            ["Choose a sensible morning order", "Wake up → Brush → Breakfast", "Breakfast → Sleep → Wake up", "School → Sleep → Brush", "Sleep → School → Wake up"],
            ["Choose a sensible evening order", "Dinner → Brush → Sleep", "Sleep → Dinner → School", "School → Sleep → Dinner", "Breakfast → School → Wake up"],
            ["Your school bag is not ready. What helps?", "Use a packing checklist", "Leave everything", "Hide the bag", "Ignore it"]
        ]
    },

    "hygiene-hero": {

        easy: [
            ["What is used to clean teeth?", "Toothbrush", "Pencil", "Spoon"],
            ["What helps clean hands?", "Soap", "Paper", "Ball"],
            ["What helps dry your body?", "Towel", "Book", "Plate"]
        ],

        medium: [
            ["When should you wash your hands?", "Before eating", "Only on Sundays", "Never", "Only at bedtime"],
            ["What should you do with dirty clothes?", "Wash them", "Keep wearing them", "Hide them", "Put them on a plate"],
            ["What should you use when sneezing?", "Tissue or elbow", "Another person's hand", "School book", "Food"]
        ],

        hard: [
            ["Choose the correct handwashing order", "Wet → Soap → Scrub → Rinse → Dry", "Dry → Soap → Leave", "Rinse → Leave", "Soap → Eat"],
            ["How long should you scrub your hands with soap?", "At least 20 seconds", "1 second", "2 seconds", "No scrubbing"],
            ["How often should you brush your teeth?", "Twice a day", "Once a month", "Once a week", "Never"]
        ]
    },

    "emotion-explorer": {

        easy: [
            ["Which word describes feeling pleased?", "Happy", "Sad", "Angry"],
            ["Which word describes feeling upset about a loss?", "Sad", "Happy", "Excited"],
            ["Which word describes feeling afraid?", "Scared", "Happy", "Relaxed"]
        ],

        medium: [
            ["Your friend gives you a gift. How might you feel?", "Happy", "Hungry", "Sleepy", "Thirsty"],
            ["You lose your favourite toy. How might you feel?", "Sad", "Hungry", "Thirsty", "Sleepy"],
            ["A sudden loud noise happens. How might you feel?", "Surprised", "Hungry", "Thirsty", "Sleepy"]
        ],

        hard: [
            ["What can help when you feel angry?", "Take a break and ask for support", "Hurt someone", "Break things", "Shout at everyone"],
            ["Your friend feels sad. What can you do?", "Ask if they want help", "Laugh at them", "Ignore their feelings", "Make fun of them"],
            ["You feel worried. What can help?", "Talk to a trusted adult", "Hide every feeling", "Blame yourself", "Be unkind"]
        ]
    }

};


// Real photographs from existing lesson folders.

const PHOTO_GROUPS = {

    animals: [
        "dog", "cat", "cow", "elephant",
        "lion", "tiger", "rabbit", "horse",
        "monkey", "giraffe"
    ],

    fruits: [
        "apple", "banana", "mango", "orange",
        "grapes", "watermelon", "pineapple",
        "papaya", "guava", "strawberry"
    ],

    vegetables: [
        "carrot", "potato", "onion", "tomato",
        "cabbage", "peas", "cucumber", "spinach"
    ],

    english: [
        "ball", "fish", "house", "kite",
        "umbrella", "van", "tree"
    ]

};

const COLOURS = {
    Red: "#E53935",
    Blue: "#2468D7",
    Green: "#289447",
    Yellow: "#F5D328",
    Pink: "#F58AB5",
    Black: "#222222",
    White: "#FFFFFF",
    Orange: "#F58A21",
    Purple: "#8D49BE"
};

const EXTRA_QUESTIONS = {

    "colour-find": {
        easy: [
            ["Find green", "Green", "Blue", "Pink"],
            ["Find pink", "Pink", "Black", "White"],
            ["Find orange", "Orange", "Red", "Green"],
            ["Find purple", "Purple", "Blue", "Yellow"],
            ["Find white", "White", "Black", "Red"],
            ["Find black", "Black", "Pink", "Orange"],
            ["Find the colour of a clear daytime sky", "Blue", "Red", "Black"]
        ],
        medium: [
            ["What colour is charcoal?", "Black", "White", "Pink", "Green"],
            ["What colour is fresh snow?", "White", "Red", "Green", "Orange"],
            ["What colour is a typical carrot?", "Orange", "Blue", "Purple", "Black"],
            ["What colour is a ripe strawberry?", "Red", "Blue", "White", "Black"],
            ["What colour is a typical lemon?", "Yellow", "Blue", "Purple", "Pink"],
            ["What colour is an emerald?", "Green", "Orange", "White", "Red"],
            ["What colour is a ripe blueberry?", "Blue", "Orange", "White", "Yellow"]
        ],
        hard: [
            ["White paint mixed with black makes?", "Grey", "Red", "Green", "Yellow"],
            ["Red paint mixed with white makes?", "Pink", "Green", "Blue", "Black"],
            ["What makes blue paint lighter?", "White", "Black", "Brown", "Red"],
            ["What makes red paint darker?", "Black", "White", "Yellow", "Pink"],
            ["Which is a warm colour?", "Orange", "Blue", "White", "Grey"],
            ["Which is a cool colour?", "Blue", "Orange", "Red", "Yellow"],
            ["Which colour is not a traditional primary paint colour?", "Green", "Red", "Yellow", "Blue"]
        ]
    },

    "animal-discovery": {
        easy: [
            ["Find the dog", "Dog", "Cow", "Lion"],
            ["Find the cat", "Cat", "Horse", "Tiger"],
            ["Find the cow", "Cow", "Rabbit", "Dog"],
            ["Find the horse", "Horse", "Cat", "Elephant"],
            ["Find the rabbit", "Rabbit", "Tiger", "Cow"],
            ["Find the monkey", "Monkey", "Lion", "Horse"],
            ["Find the giraffe", "Giraffe", "Dog", "Cat"]
        ],
        medium: [
            ["Which animal neighs?", "Horse", "Cat", "Cow", "Dog"],
            ["Which animal has a mane?", "Lion", "Rabbit", "Cow", "Cat"],
            ["Which animal has long ears?", "Rabbit", "Tiger", "Lion", "Monkey"],
            ["Which animal is often kept for milk?", "Cow", "Lion", "Tiger", "Cat"],
            ["Which animal often climbs trees?", "Monkey", "Cow", "Horse", "Elephant"],
            ["Which animal has very large ears and a trunk?", "Elephant", "Dog", "Cat", "Rabbit"],
            ["Which animal has hooves and is often ridden?", "Horse", "Cat", "Dog", "Monkey"]
        ],
        hard: [
            ["Which animal mainly eats grass?", "Cow", "Tiger", "Lion", "Cat"],
            ["Which animal mainly hunts other animals?", "Lion", "Cow", "Horse", "Rabbit"],
            ["Which animal can reach leaves high in trees?", "Giraffe", "Dog", "Rabbit", "Cat"],
            ["Which animal is commonly a household pet?", "Cat", "Tiger", "Lion", "Elephant"],
            ["Which animal is a wild striped big cat?", "Tiger", "Cow", "Dog", "Horse"],
            ["Which animal uses a trunk to collect food?", "Elephant", "Lion", "Rabbit", "Cat"],
            ["Which animal is known for hopping?", "Rabbit", "Horse", "Cow", "Elephant"]
        ]
    },

    "fruit-finder": {
        easy: [
            ["Find the apple", "Apple", "Mango", "Banana"],
            ["Find the orange", "Orange", "Grapes", "Papaya"],
            ["Find the grapes", "Grapes", "Apple", "Mango"],
            ["Find the pineapple", "Pineapple", "Banana", "Orange"],
            ["Find the papaya", "Papaya", "Apple", "Grapes"],
            ["Find the guava", "Guava", "Mango", "Banana"],
            ["Find the strawberry", "Strawberry", "Watermelon", "Apple"]
        ],
        medium: [
            ["Which fruit is often red and heart-shaped?", "Strawberry", "Banana", "Papaya", "Grapes"],
            ["Which fruit has a rough spiky outer skin?", "Pineapple", "Apple", "Banana", "Grapes"],
            ["Which fruit is often divided into juicy segments?", "Orange", "Apple", "Mango", "Guava"],
            ["Which fruit is commonly made into raisins?", "Grapes", "Banana", "Apple", "Papaya"],
            ["Which fruit has a large flat stone?", "Mango", "Grapes", "Banana", "Strawberry"],
            ["Which fruit has a curved shape?", "Banana", "Orange", "Apple", "Guava"],
            ["Which fruit often has green skin and pink or white flesh?", "Guava", "Banana", "Orange", "Pineapple"]
        ],
        hard: [
            ["Which fruit is a citrus fruit?", "Orange", "Mango", "Banana", "Apple"],
            ["Which fruit grows on a grapevine?", "Grapes", "Apple", "Orange", "Mango"],
            ["Which fruit has a core containing seeds?", "Apple", "Banana", "Pineapple", "Strawberry"],
            ["Which fruit has a single large stone inside?", "Mango", "Grapes", "Orange", "Papaya"],
            ["Which fruit is commonly dried into banana chips?", "Banana", "Apple", "Orange", "Grapes"],
            ["What should you do before eating an unpeeled apple?", "Wash it", "Paint it", "Hide it", "Throw it"],
            ["Which is a good way to prepare a fruit salad?", "Wash and cut suitable fruits", "Add soap", "Use dirty utensils", "Add paper"]
        ]
    },

    "vegetable-hunt": {
        easy: [
            ["Find the cabbage", "Cabbage", "Potato", "Onion"],
            ["Find the tomato", "Tomato", "Carrot", "Peas"],
            ["Find the peas", "Peas", "Onion", "Potato"],
            ["Find the cucumber", "Cucumber", "Carrot", "Onion"],
            ["Find the spinach", "Spinach", "Potato", "Tomato"],
            ["Find the long orange vegetable", "Carrot", "Onion", "Cabbage"],
            ["Find the small round green vegetable", "Peas", "Carrot", "Potato"]
        ],
        medium: [
            ["Which vegetable grows in pods?", "Peas", "Carrot", "Onion", "Potato"],
            ["Which vegetable is commonly used in chips?", "Potato", "Spinach", "Peas", "Cabbage"],
            ["Which vegetable is commonly long and green?", "Cucumber", "Onion", "Potato", "Tomato"],
            ["Which vegetable has edible green leaves?", "Spinach", "Potato", "Carrot", "Onion"],
            ["Which vegetable may make your eyes water when cut?", "Onion", "Peas", "Carrot", "Cucumber"],
            ["Which vegetable is commonly red when ripe?", "Tomato", "Cabbage", "Peas", "Potato"],
            ["Which vegetable is often shaped like a round leafy head?", "Cabbage", "Carrot", "Onion", "Cucumber"]
        ],
        hard: [
            ["Which vegetable is a bulb?", "Onion", "Carrot", "Potato", "Peas"],
            ["Which vegetable contains edible seeds in pods?", "Peas", "Spinach", "Cabbage", "Carrot"],
            ["Which is a leafy vegetable?", "Cabbage", "Potato", "Carrot", "Onion"],
            ["Which is botanically a fruit used as a vegetable?", "Tomato", "Carrot", "Potato", "Spinach"],
            ["Which vegetable stores food in an underground stem?", "Potato", "Spinach", "Peas", "Cabbage"],
            ["What should you do before preparing vegetables?", "Wash them", "Paint them", "Add soap", "Drop them"],
            ["Where should spoiled vegetables go?", "Suitable waste bin", "School bag", "Clean plate", "Book shelf"]
        ]
    },

    "shape-world": {
        easy: [
            ["Find the rectangle", "Rectangle", "Circle", "Triangle"],
            ["Find the oval", "Oval", "Square", "Triangle"],
            ["Find the shape with no corners", "Circle", "Square", "Triangle"],
            ["Find the shape with three corners", "Triangle", "Circle", "Oval"],
            ["Find the long four-sided shape", "Rectangle", "Circle", "Triangle"],
            ["Find the shape like an egg", "Oval", "Square", "Triangle"],
            ["Find the shape with four equal sides and right angles", "Square", "Circle", "Oval"]
        ],
        medium: [
            ["What shape is a typical pizza slice?", "Triangle", "Circle", "Square", "Oval"],
            ["What shape is a typical notebook?", "Rectangle", "Circle", "Triangle", "Oval"],
            ["What shape is a round wall clock?", "Circle", "Square", "Triangle", "Rectangle"],
            ["What shape is a square floor tile?", "Square", "Circle", "Triangle", "Oval"],
            ["Which shape resembles an egg?", "Oval", "Square", "Triangle", "Rectangle"],
            ["How many corners does a triangle have?", "3", "2", "4", "5"],
            ["How many corners does a rectangle have?", "4", "2", "3", "5"]
        ],
        hard: [
            ["Square, circle, square, circle. Next?", "Square", "Triangle", "Oval", "Rectangle"],
            ["Oval, triangle, oval, triangle. Next?", "Oval", "Circle", "Square", "Rectangle"],
            ["Circle, circle, square, circle, circle. Next?", "Square", "Triangle", "Oval", "Rectangle"],
            ["Triangle, square, circle, triangle, square. Next?", "Circle", "Oval", "Rectangle", "Square"],
            ["How many sides do two triangles have altogether?", "6", "4", "5", "8"],
            ["How many corners do two squares have altogether?", "8", "4", "6", "10"],
            ["Which shape has opposite sides equal and four right angles?", "Rectangle", "Triangle", "Circle", "Oval"]
        ]
    },

    "alphabet-adventure": {
        easy: [
            ["Find the letter E", "E", "F", "G"],
            ["Find the letter H", "H", "I", "J"],
            ["Find the letter K", "K", "L", "M"],
            ["Find the letter O", "O", "P", "Q"],
            ["Find the letter R", "R", "S", "T"],
            ["Find the letter U", "U", "V", "W"],
            ["Find the letter Z", "Z", "X", "Y"]
        ],
        medium: [
            ["Which word begins with D?", "Dog", "Apple", "Cat", "Ball"],
            ["Which word begins with E?", "Elephant", "Fish", "Dog", "Cat"],
            ["Which word begins with F?", "Fish", "Dog", "Apple", "Ball"],
            ["Which word begins with G?", "Grapes", "Fish", "Mango", "Apple"],
            ["Which word begins with H?", "House", "Kite", "Dog", "Apple"],
            ["Which word begins with K?", "Kite", "Ball", "Cat", "Tree"],
            ["Which word begins with M?", "Mango", "Apple", "Dog", "Fish"]
        ],
        hard: [
            ["Complete the word B _ LL", "A", "E", "I", "U"],
            ["Complete the word F _ SH", "I", "A", "E", "U"],
            ["Complete the word M _ NGO", "A", "E", "I", "U"],
            ["Complete the word TR _ E", "E", "A", "I", "O"],
            ["Complete the word K _ TE", "I", "A", "O", "U"],
            ["Which letter comes after P?", "Q", "O", "R", "S"],
            ["Which letter comes before Z?", "Y", "X", "W", "V"]
        ]
    },

    "odd-one-out": {
        easy: [
            ["Find the different animal", "Dog", "Cat", "Cat", "Cat"],
            ["Find the different fruit", "Mango", "Banana", "Banana", "Banana"],
            ["Find the different letter", "B", "A", "A", "A"],
            ["Find the different number", "5", "2", "2", "2"],
            ["Find the different shape here", "Square", "Oval", "Oval", "Oval"],
            ["Find the different vegetable", "Carrot", "Potato", "Potato", "Potato"],
            ["Find the different colour here", "Green", "Yellow", "Yellow", "Yellow"]
        ],
        medium: [
            ["Which is not a shape?", "Apple", "Circle", "Square", "Triangle"],
            ["Which is not a colour?", "Dog", "Red", "Blue", "Green"],
            ["Which is not a letter?", "5", "A", "B", "C"],
            ["Which is not a number?", "M", "1", "2", "3"],
            ["Which is not a bird?", "Cow", "Crow", "Parrot", "Sparrow"],
            ["Which is not furniture?", "Banana", "Chair", "Table", "Bed"],
            ["Which is not a school supply?", "Tiger", "Pencil", "Notebook", "Eraser"]
        ],
        hard: [
            ["Which is not a domestic animal?", "Tiger", "Cow", "Dog", "Cat"],
            ["Which is not a leafy vegetable?", "Potato", "Spinach", "Cabbage", "Lettuce"],
            ["Which is not a unit of time?", "Kilogram", "Second", "Minute", "Hour"],
            ["Which is not a musical instrument?", "Spoon", "Piano", "Flute", "Guitar"],
            ["Which is not a part of the body?", "Chair", "Hand", "Leg", "Eye"],
            ["Which is not a day of the week?", "January", "Monday", "Tuesday", "Friday"],
            ["Which is not a means of communication?", "Potato", "Telephone", "Letter", "Email"]
        ]
    },

    "virtual-supermarket": {
        easy: [
            ["Find something used for writing", "Pencil", "Milk", "Soap"],
            ["Find a vegetable", "Carrot", "Apple", "Book"],
            ["Find something used to wash hands", "Soap", "Ball", "Pencil"],
            ["Find something used for reading", "Book", "Banana", "Towel"],
            ["Find something used to carry groceries", "Shopping bag", "Toothbrush", "Pencil"],
            ["Find something to dry your hands", "Towel", "Apple", "Plate"],
            ["Find a common breakfast food", "Bread", "Soap", "Notebook"]
        ],
        medium: [
            ["Bread costs ₹20. What should you pay?", "₹20", "₹10", "₹5", "₹50"],
            ["Soap costs ₹30. What should you pay?", "₹30", "₹10", "₹20", "₹50"],
            ["Two bananas cost ₹5 each. Total?", "₹10", "₹5", "₹20", "₹15"],
            ["Three pencils cost ₹5 each. Total?", "₹15", "₹10", "₹20", "₹5"],
            ["A book costs ₹40. Which amount is enough?", "₹50", "₹10", "₹20", "₹30"],
            ["You have ₹20 and spend ₹10. Remaining?", "₹10", "₹20", "₹5", "₹30"],
            ["Two apples cost ₹10 each. Total?", "₹20", "₹10", "₹30", "₹40"]
        ],
        hard: [
            ["You have ₹100 and spend ₹75. Change?", "₹25", "₹15", "₹35", "₹50"],
            ["Three notebooks cost ₹20 each. Total?", "₹60", "₹40", "₹50", "₹80"],
            ["You have ₹50. Can you buy a ₹60 book?", "No", "Yes", "Always", "It costs nothing"],
            ["Rice costs ₹40 and milk ₹30. Total?", "₹70", "₹50", "₹60", "₹80"],
            ["Pay ₹100 for groceries costing ₹85. Change?", "₹15", "₹10", "₹25", "₹35"],
            ["Four oranges cost ₹5 each. Total?", "₹20", "₹10", "₹15", "₹25"],
            ["You have ₹100 and spend ₹30 and ₹20. Remaining?", "₹50", "₹40", "₹60", "₹70"]
        ]
    },

    "road-safety": {
        easy: [
            ["Which traffic signal warns you to prepare to stop?", "Yellow", "Blue", "White"],
            ["Which traffic light allows vehicles to proceed when safe?", "Green", "Red", "Pink"],
            ["Who manages road traffic?", "Traffic police", "Doctor", "Teacher"],
            ["What protects your head while cycling?", "Helmet", "Book", "Bag"],
            ["What helps you cross at a signal?", "Pedestrian signal", "Television", "Clock"],
            ["Where should passengers sit in a moving bus?", "Passenger seat", "Doorway", "Driver seat"],
            ["What should you follow on the road?", "Traffic rules", "Games", "Songs"]
        ],
        medium: [
            ["Where is a safer place to play?", "Playground", "Busy road", "Traffic junction", "Parking exit"],
            ["What should you do at a red pedestrian signal?", "Wait", "Run across", "Ignore it", "Follow traffic"],
            ["What should you do when getting off a bus?", "Wait until it stops", "Jump early", "Push others", "Rush"],
            ["What helps you stay visible at night?", "Reflective clothing", "Closed eyes", "Dark blanket", "Headphones"],
            ["What should you avoid while crossing?", "Using a phone", "Checking traffic", "Following signals", "Walking carefully"],
            ["Where should you stand while waiting to cross?", "Safely back from the road", "Traffic lane", "Middle of road", "Vehicle path"],
            ["Who can help if you are lost near a road?", "Trusted adult or police officer", "Nobody", "Toy", "Pet"]
        ],
        hard: [
            ["The pedestrian signal changes before you cross. What now?", "Wait for the next safe signal", "Run", "Ignore it", "Push others"],
            ["A ball rolls onto a busy road. What should you do?", "Stay safe and ask an adult", "Chase it", "Run into traffic", "Close your eyes"],
            ["Your bus has not stopped completely. What should you do?", "Wait until it stops", "Jump out", "Open the door", "Push past others"],
            ["You are unsure whether it is safe to cross. What helps?", "Ask a trusted adult", "Guess", "Run", "Ignore traffic"],
            ["There is no footpath and traffic is busy. What helps?", "Ask an adult for a safer route", "Play on the road", "Run between cars", "Ignore vehicles"],
            ["Your seat belt is not fastened. What should you do?", "Fasten it before travelling", "Ignore it", "Stand up", "Open the door"],
            ["An emergency vehicle is approaching. What should a pedestrian do?", "Stay safely clear", "Block its path", "Chase it", "Stand in traffic"]
        ]
    },

    "daily-routine": {
        easy: [
            ["What helps you wake up on time?", "Alarm clock", "Plate", "Spoon"],
            ["What do you use to brush teeth?", "Toothbrush", "Notebook", "Ball"],
            ["What do you carry books in?", "School bag", "Cup", "Pillow"],
            ["What do you wear on your feet?", "Shoes", "Gloves", "Hat"],
            ["Where do you sleep?", "Bed", "Desk", "Shelf"],
            ["What meal is commonly eaten at midday?", "Lunch", "Breakfast", "Midnight snack"],
            ["What helps you know the time?", "Clock", "Plate", "Pencil"]
        ],
        medium: [
            ["What should you do with used clothes?", "Put them in a laundry basket", "Put them on food", "Hide them", "Throw them outside"],
            ["What should you do after finishing homework?", "Put materials away", "Tear books", "Hide pencils", "Leave everything outside"],
            ["What should you do when thirsty?", "Drink water", "Eat paper", "Ignore it", "Throw your cup"],
            ["What helps you prepare for tomorrow?", "Make a checklist", "Lose your bag", "Hide your books", "Forget everything"],
            ["What should you do before going to bed?", "Follow your bedtime routine", "Pack lunch at school", "Go to class", "Wear a school bag"],
            ["Where should you keep your school books?", "A suitable shelf or bag", "Bathroom floor", "Road", "Kitchen sink"],
            ["What helps you remember daily tasks?", "Picture schedule", "Broken clock", "Empty plate", "Random guessing"]
        ],
        hard: [
            ["Choose a sensible school preparation order", "Dress → Pack bag → Leave", "Leave → Sleep → Dress", "Sleep → Leave → Pack", "Leave → Pack → Wake"],
            ["Choose a sensible meal order", "Wash hands → Eat → Clear plate", "Eat → Sleep → Wash", "Clear plate → Sleep → Eat", "Eat → Throw plate → Leave"],
            ["You forget an activity. What helps?", "Check your schedule", "Hide the schedule", "Give up", "Ignore it"],
            ["You finish playing. What should you do?", "Put toys away", "Break toys", "Hide all toys", "Leave them in a walkway"],
            ["You need to leave on time. What helps?", "Prepare your things early", "Lose your shoes", "Ignore the clock", "Forget your bag"],
            ["You feel tired during study. What can help?", "Take a short break", "Never rest", "Skip all meals", "Ignore discomfort"],
            ["Your routine changes unexpectedly. What helps?", "Ask for support and check the new plan", "Give up", "Hide the plan", "Blame others"]
        ]
    },

    "hygiene-hero": {
        easy: [
            ["What is used with a toothbrush?", "Toothpaste", "Paint", "Glue"],
            ["What helps tidy your hair?", "Comb", "Plate", "Book"],
            ["What do you use to wash your body?", "Water and soap", "Paper", "Pencil"],
            ["Where should used tissues go?", "Waste bin", "School bag", "Dining plate"],
            ["What should you wear after bathing?", "Clean clothes", "Dirty clothes", "Wet towel"],
            ["What helps keep nails clean?", "Washing hands", "Painting walls", "Reading books"],
            ["What helps clean your face?", "Clean water", "Glue", "Ink"]
        ],
        medium: [
            ["When should you wash hands after playing?", "When they are dirty", "Never", "Next month", "Only at night"],
            ["Should you share your toothbrush?", "No", "Yes", "Always", "Every day"],
            ["What should you use to dry clean hands?", "Clean towel", "Dirty floor", "Shoes", "Notebook"],
            ["What should you do after coughing into a tissue?", "Dispose of it and wash hands", "Reuse it forever", "Put it on food", "Share it"],
            ["What should you do with dirty dishes?", "Wash them", "Hide them", "Wear them", "Put them in bed"],
            ["What helps keep your room clean?", "Put waste in a bin", "Scatter waste", "Hide rubbish", "Spill food"],
            ["What should you do before preparing food?", "Wash hands", "Touch rubbish", "Skip cleaning", "Use dirty plates"]
        ],
        hard: [
            ["Choose the correct toothbrushing preparation", "Toothbrush → Toothpaste → Brush gently", "Soap → Brush → Eat", "Paint → Brush → Sleep", "Brush → Glue → Eat"],
            ["You find a dirty drinking cup. What should you do?", "Wash it before use", "Drink immediately", "Hide it", "Share it"],
            ["Your clothes become sweaty. What helps?", "Change into clean clothes", "Never change", "Hide them", "Ignore discomfort"],
            ["You sneeze without a tissue. What should you use?", "Your elbow", "Another person's face", "Food", "A book"],
            ["Your hands are dirty before lunch. What comes first?", "Wash hands with soap", "Eat immediately", "Touch everyone's food", "Wipe on the floor"],
            ["You notice tooth pain. What should you do?", "Tell a trusted adult", "Ignore it forever", "Hide it", "Stop asking for help"],
            ["You need help with a hygiene task. What should you do?", "Ask a trusted caregiver", "Give up", "Hide the problem", "Feel ashamed"]
        ]
    },

    "emotion-explorer": {
        easy: [
            ["Which feeling means being peaceful?", "Calm", "Angry", "Scared"],
            ["Which feeling means being very pleased?", "Excited", "Sad", "Angry"],
            ["Which feeling means being annoyed?", "Angry", "Happy", "Calm"],
            ["Which feeling means something unexpected happened?", "Surprised", "Hungry", "Sleepy"],
            ["Which feeling means wanting something to go well?", "Hopeful", "Angry", "Sleepy"],
            ["Which feeling means being concerned?", "Worried", "Excited", "Relaxed"],
            ["Which feeling means being satisfied with your effort?", "Proud", "Scared", "Angry"]
        ],
        medium: [
            ["You finish a difficult puzzle. How might you feel?", "Proud", "Thirsty", "Hungry", "Sleepy"],
            ["You hear unexpected good news. How might you feel?", "Surprised", "Hungry", "Thirsty", "Sleepy"],
            ["You are waiting for an important result. How might you feel?", "Worried", "Hungry", "Thirsty", "Sleepy"],
            ["You sit in a quiet comfortable place. How might you feel?", "Calm", "Hungry", "Thirsty", "Sleepy"],
            ["Someone damages your favourite toy. How might you feel?", "Upset", "Hungry", "Thirsty", "Sleepy"],
            ["You are looking forward to a fun activity. How might you feel?", "Excited", "Hungry", "Thirsty", "Sleepy"],
            ["A friend thanks you for helping. How might you feel?", "Happy", "Hungry", "Thirsty", "Sleepy"]
        ],
        hard: [
            ["A friend needs some space. What can you do?", "Respect their request", "Force them to play", "Follow them everywhere", "Shout"],
            ["You feel overwhelmed by noise. What can help?", "Ask for a quieter place", "Ignore discomfort", "Break objects", "Blame everyone"],
            ["You make a mistake while learning. What helps?", "Try again or ask for help", "Give up forever", "Hide your work", "Insult yourself"],
            ["Someone looks upset. What is a helpful response?", "Ask how they feel", "Assume everything", "Laugh", "Make fun"],
            ["You disagree with a friend. What can you do?", "Talk calmly and listen", "Push them", "Break their things", "Shout insults"],
            ["You feel nervous about a new activity. What helps?", "Ask someone to explain it", "Hide every feeling", "Blame others", "Give up"],
            ["You feel happy about your progress. What can you do?", "Celebrate your effort", "Compare yourself negatively", "Mock others", "Ignore your work"]
        ]
    }
};


// ==========================================
// ADD EXTRA QUESTIONS WITHOUT DUPLICATES
// ==========================================

for (const [gameName, levels] of Object.entries(EXTRA_QUESTIONS)) {

    if (!GAME_DATA[gameName]) {
        GAME_DATA[gameName] = {};
    }

    for (const [difficulty, questions] of Object.entries(levels)) {

        const existing =
            GAME_DATA[gameName][difficulty] || [];

        const combined = [
            ...existing,
            ...questions
        ];

        GAME_DATA[gameName][difficulty] = [
            ...new Map(
                combined.map(question => [
                    question[0].trim().toLowerCase(),
                    question
                ])
            ).values()
        ];
    }
}

COLOURS.Grey = "#808080";

console.log("MindVerse question bank expanded.");

console.table(
    Object.entries(GAME_DATA).map(
        ([name, levels]) => ({
            Game: name,
            Easy: levels.easy?.length || 0,
            Medium: levels.medium?.length || 0,
            Hard: levels.hard?.length || 0
        })
    )
);
