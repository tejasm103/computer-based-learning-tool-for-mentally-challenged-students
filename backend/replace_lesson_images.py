
import download_lesson_images as downloader


downloader.DATA = {

    "english": {

        "dog": "Golden retriever dog standing full body",

        "grapes": "Fresh green grape bunch fruit",

        "kite": "Colorful diamond shaped flying kite",

        "ice": "Transparent ice cubes on white background",

        "mango": "Ripe yellow mango fruit",

        "parrot": "Green rose ringed parakeet bird",

        "queen": "Queen wearing royal crown portrait",

        "rabbit": "Domestic white rabbit animal",

        "sun": "Bright sun in blue sky",

        "tree": "Single green leafy tree",

        "van": "White passenger minivan side view",

        "water": "Clear drinking water in glass",

        "zebra": "Plains zebra full body grassland",

    },

    "animals": {

        "cow": "Domestic dairy cow full body grass field",

        "dog": "Labrador retriever dog full body",

        "horse": "Brown horse full body green pasture",

        "rabbit": "Brown domestic rabbit full body",

    },

    "fruits": {

        "grapes": "Fresh purple grapes bunch fruit",

    },

}


if __name__ == "__main__":

    print("=" * 50)

    print("MINDVERSE REPLACEMENT IMAGE DOWNLOADER")

    print("=" * 50)

    downloader.main()
