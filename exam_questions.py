import random

EXAM_QUESTION_POOL = [
    {
        "id": 1,
        "question": "What does 'AI' stand for?",
        "options": ["Artificial Intelligence", "Automated Internet", "Advanced Information", "Apple Interface"],
        "answer": "Artificial Intelligence",
        "explanation": "AI stands for Artificial Intelligence—computer tools designed to do tasks that usually need human thinking."
    },
    {
        "id": 2,
        "question": "What is a 'prompt' when using an AI tool?",
        "options": ["The instruction or question you type to the AI", "The power button on a laptop", "A type of computer virus", "A screen brightness setting"],
        "answer": "The instruction or question you type to the AI",
        "explanation": "A prompt is the message, question, or instruction you give an AI."
    },
    {
        "id": 3,
        "question": "What is 'prompt engineering'?",
        "options": ["Writing clear, helpful instructions so AI gives better answers", "Building computer monitors in a factory", "Repairing broken keyboards", "Installing Wi-Fi cables"],
        "answer": "Writing clear, helpful instructions so AI gives better answers",
        "explanation": "Prompt engineering means wording your instructions clearly so the AI understands what you want."
    },
    {
        "id": 4,
        "question": "What is 'context engineering'?",
        "options": ["Giving the AI the right background details, goal, and rules so its answer fits your situation", "Changing the computer wallpaper", "Deleting old files from a flash drive", "Turning off the speakers"],
        "answer": "Giving the AI the right background details, goal, and rules so its answer fits your situation",
        "explanation": "Context engineering is about providing the helpful background information and situation around your request."
    },
    {
        "id": 5,
        "question": "Which of these is an example of an AI chat tool?",
        "options": ["Google Gemini", "Google Chrome", "Firefox", "Youtube"],
        "answer": "Google Gemini",
        "explanation": "Google Gemini is an AI tool that can chat, answer questions, brainstorm ideas, and help with tasks."
    },
    
    {
        "id": 7,
        "question": "Which prompt gives a clearer request?",
        "options": [
            "Explain how plants make food in 3 simple bullet points for a beginner",
            "Plants",
            "Tell me stuff",
            "Do something good"
        ],
        "answer": "Explain how plants make food in 3 simple bullet points for a beginner",
        "explanation": "It states the topic, format (bullet points), length (3 points), and level (beginner)."
    },
    {
        "id": 8,
        "question": "Why is adding background context helpful in a prompt?",
        "options": ["It helps the AI match your exact situation, audience, and goal", "It makes the keyboard type faster", "It charges the battery", "It removes all spelling mistakes automatically"],
        "answer": "It helps the AI match your exact situation, audience, and goal",
        "explanation": "Without context, AI has to guess who the answer is for or what situation you are in."
    },
    {
        "id": 9,
        "question": "Suppose you want a study tip for an upcoming math test. Which adds good context?",
        "options": [
            "I am a student preparing for a fractions test tomorrow and find word problems tricky. Give me 3 study tips.",
            "Math tips.",
            "Help me now.",
            "Fractions."
        ],
        "answer": "I am a student preparing for a fractions test tomorrow and find word problems tricky. Give me 3 study tips.",
        "explanation": "Sharing your goal (fractions test tomorrow) and challenge (word problems) gives useful context."
    },
    {
        "id": 10,
        "question": "Can an AI sometimes give wrong or made-up facts?",
        "options": ["Yes, so you should always double-check important facts", "No, AI is never wrong", "Only when the room is dark", "Only on Sundays"],
        "answer": "Yes, so you should always double-check important facts",
        "explanation": "AI tools can make mistakes or invent details, so checking facts is always smart."
    },
    {
        "id": 11,
        "question": "What should you NEVER type into an AI prompt?",
        "options": ["Your passwords, home address, or private personal details", "A question about the solar system", "A request for 5 study ideas", "A prompt asking for a short story"],
        "answer": "Your passwords, home address, or private personal details",
        "explanation": "Keep private information like passwords and addresses safe and out of prompts."
    },
    {
        "id": 12,
        "question": "What does giving the AI a 'role' in your prompt do?",
        "options": ["It sets the style or point of view, like 'Act as a friendly science tutor'", "It turns off the monitor", "It saves your file to a USB stick", "It mutes the sound"],
        "answer": "It sets the style or point of view, like 'Act as a friendly science tutor'",
        "explanation": "A role tells AI how to speak and explain things—for example, friendly, clear, and easy to follow."
    },
    {
        "id": 13,
        "question": "If an AI answer is too long or confusing, what is a good next step?",
        "options": ["Follow up with a clearer prompt like 'Make this shorter and use simple words'", "Unplug the computer", "Stop using the internet forever", "Type random letters"],
        "answer": "Follow up with a clearer prompt like 'Make this shorter and use simple words'",
        "explanation": "Refining your prompt step by step helps you get a much better answer."
    },
    
    {
        "id": 15,
        "question": "Which part of a prompt tells the AI HOW to organize its answer?",
        "options": ["Format instructions, such as 'Use a numbered list' or 'Write 1 short paragraph'", "The computer mouse", "The scroll bar", "The capslock light"],
        "answer": "Format instructions, such as 'Use a numbered list' or 'Write 1 short paragraph'",
        "explanation": "Format instructions tell AI whether you want a list, short summary, table, or steps."
    },
    {
        "id": 16,
        "question": "Why does giving 1 or 2 examples in a prompt help?",
        "options": ["It shows the AI the exact style or pattern you want", "It makes the screen bigger", "It deletes your browser history", "It speeds up Wi-Fi"],
        "answer": "It shows the AI the exact style or pattern you want",
        "explanation": "Examples show AI clearly what a good answer looks like before it writes the rest."
    },
    {
        "id": 17,
        "question": "In context engineering, what happens when you give AI a short paragraph and say 'Use ONLY the facts in this paragraph'?",
        "options": ["You keep the AI focused on that specific information instead of bringing in outside guesses", "You turn the text into an MP3 song", "You close the tab", "You format a hard drive"],
        "answer": "You keep the AI focused on that specific information instead of bringing in outside guesses",
        "explanation": "Supplying the exact text and setting a clear rule keeps the response grounded in what you gave."
    },
    {
        "id": 18,
        "question": "Which everyday app uses AI to suggest videos or content based on activity?",
        "options": ["YouTube", "Microsoft Word", "Chrome", "Gemini"],
        "answer": "YouTube",
        "explanation": "Recommendation feeds use AI to suggest videos people may enjoy."
    },
    {
        "id": 19,
        "question": "What is a helpful way to use AI for school learning?",
        "options": ["To brainstorm ideas, quiz yourself, and understand hard topics better", "To copy answers without reading or learning anything", "To cheat on a closed test", "To share classmates' personal info"],
        "answer": "To brainstorm ideas, quiz yourself, and understand hard topics better",
        "explanation": "AI works best as a study helper that supports your own thinking and learning."
    },
    {
        "id": 20,
        "question": "What makes a prompt 'vague or unclear'?",
        "options": ["Leaving out important details so the request is unclear, like just typing 'Write about space'", "Stating the topic, audience, and length clearly", "Giving a clear example", "Asking a specific question"],
        "answer": "Leaving out important details so the request is unclear, like just typing 'Write about space'",
        "explanation": "Vague prompts leave too much guesswork because they don't say what part of the topic you want."
    },
    {
        "id": 21,
        "question": "Which details are most helpful for an AI image prompt?",
        "options": ["What the subject is, what it is doing, where it is, and the style (like cartoon or photo)", "Your password and email", "The file size in megabytes", "Your screen resolution number"],
        "answer": "What the subject is, what it is doing, where it is, and the style (like cartoon or photo)",
        "explanation": "Describing the subject, action, setting, and style helps generate a clearer image."
    },
    {
        "id": 22,
        "question": "What does 'iterating' on a prompt mean?",
        "options": ["Improving your prompt based on the result you got so the next answer is even better", "Typing the same prompt 50 times without changing a word", "Turning off the computer", "Deleting the keyboard driver"],
        "answer": "Improving your prompt based on the result you got so the next answer is even better",
        "explanation": "Iterating means testing a prompt, checking the result, and adjusting your wording to improve it."
    },
    {
        "id": 23,
        "question": "Which prompt includes both a clear task and helpful context?",
        "options": [
            "I am making a school club poster about saving water. Give me 4 short catchy slogans.",
            "Slogans.",
            "Water.",
            "Make poster."
        ],
        "answer": "I am making a school club poster about saving water. Give me 4 short catchy slogans.",
        "explanation": "It explains the context (a school club poster about saving water) and the task (4 short slogans)."
    },
    {
        "id": 24,
        "question": "What is a 'chatbot'?",
        "options": ["A computer program that can chat and answer questions with text or voice", "A metal robot that sweeps floors", "A type of battery", "A computer mouse"],
        "answer": "A computer program that can chat and answer questions with text or voice",
        "explanation": "A chatbot is a conversational program that replies to messages and questions."
    },
    
    {
        "id": 26,
        "question": "What is a 'constraint' do in prompt engineering?",
        "options": ["A rule or limit you set in your prompt, such as 'under 100 words' or 'no technical words'", "A broken spacebar", "A slow internet connection", "A popup ad"],
        "answer": "A rule or limit you set in your prompt, such as 'under 100 words' or 'no technical words'",
        "explanation": "Constraints set boundaries like word count, tone, or what to avoid."
    },
    {
        "id": 27,
        "question": "Which constraint helps keep an explanation easy for a younger student?",
        "options": ["'Explain using everyday words and one real-life example'", "'Use only advanced jargon'", "'Write 10 pages'", "'Do not use spaces'"],
        "answer": "'Explain using everyday words and one real-life example'",
        "explanation": "Asking for everyday words and a real-life example makes explanations clearer."
    },
    {
        "id": 28,
        "question": "What is 'context' in everyday communication and AI prompting?",
        "options": ["The background facts, situation, and purpose around what you are asking", "The underline under a misspelled word", "The copy-paste shortcut", "The battery percentage"],
        "answer": "The background facts, situation, and purpose around what you are asking",
        "explanation": "Context is the surrounding information that gives meaning to your request."
    },
    {
        "id": 29,
        "question": "If you paste your rough draft into a prompt and ask for feedback, what are you providing?",
        "options": ["Context (your actual draft) so the AI can give specific help instead of guessing", "A virus scan", "A printer driver", "A screen lock"],
        "answer": "Context (your actual draft) so the AI can give specific help instead of guessing",
        "explanation": "Sharing your draft gives the AI concrete context to review and improve."
    },
    
    {
        "id": 31,
        "question": "Which prompt is best for practicing a topic before a test?",
        "options": [
            "Quiz me with 5 easy multiple-choice questions on basic electricity, one at a time, and explain each answer after I reply.",
            "Electricity.",
            "Test me.",
            "I need to know more about School."
        ],
        "answer": "Quiz me with 5 easy multiple-choice questions on basic electricity, one at a time, and explain each answer after I reply.",
        "explanation": "It gives the topic, format, pace ('one at a time'), and follow-up behavior (explanations)."
    },
   
    
    {
        "id": 34,
        "question": "Why should you check AI-generated code or study notes before using them?",
        "options": ["To make sure they are accurate, complete, and make sense for your task", "Because AI never finishes sentences", "Because text disappears after 1 minute", "Because it costs extra battery"],
        "answer": "To make sure they are accurate, complete, and make sense for your task",
        "explanation": "Reviewing AI output catches mistakes and ensures it fits what you need."
    },
   
    {
        "id": 36,
        "question": "Which prompt uses examples to guide the pattern?",
        "options": [
            "Turn each topic into a 3-word title. Example: 'Healthy eating' -> 'Eat Smart Daily'. Topic: 'Saving water'.",
            "Tell me everything about water.",
            "Write a long essay.",
            "Random facts."
        ],
        "answer": "Turn each topic into a 3-word title. Example: 'Healthy eating' -> 'Eat Smart Daily'. Topic: 'Saving water'.",
        "explanation": "Giving an example shows the exact style and length expected for the new topic."
    },
    {
        "id": 37,
        "question": "In context engineering, why is telling AI WHO the reader is so useful?",
        "options": ["An answer for a younger student looks very different from an answer for an older student or teacher", "Because AI cannot read capital letters", "Because it changes the font color automatically", "Because it saves storage space"],
        "answer": "An answer for a younger student looks very different from an answer for an older student or teacher",
        "explanation": "Knowing the audience helps AI pick the right tone, vocabulary, and level of detail."
    },
    {
        "id": 38,
        "question": "What happens if you give an AI too many mixed-up topics in one messy prompt?",
        "options": ["The answer can become scattered or miss part of what you wanted", "The computer catches fire", "The mouse stops moving", "The internet disconnects"],
        "answer": "The answer can become scattered or miss part of what you wanted",
        "explanation": "Clear, focused prompts help the AI give organized and complete answers."
    },
    
    
    {
        "id": 41,
        "question": "Which prompt is best for summarizing a long reading passage?",
        "options": [
            "Summarize this passage in 5 short bullet points focusing only on the main ideas.",
            "Passage.",
            "Read.",
            "Long text."
        ],
        "answer": "Summarize this passage in 5 short bullet points focusing only on the main ideas.",
        "explanation": "It specifies the task (summarize), format (5 bullet points), and focus (main ideas)."
    },
    
    {
        "id": 43,
        "question": "Which step comes BEFORE writing a detailed prompt?",
        "options": ["Deciding what you actually want the AI to help you with and what context matters", "Closing the browser", "Deleting your work", "Unplugging the monitor"],
        "answer": "Deciding what you actually want the AI to help you with and what context matters",
        "explanation": "Knowing your goal and key details first makes your prompt much easier to write."
    },
    {
        "id": 44,
        "question": "If an AI gives a great answer but adds extra details you didn't ask for, what can you say?",
        "options": ["'Keep only the facts directly answering my question and remove extra details'", "'Delete the internet'", "'Type in all caps'", "'Give me 500 pages'"],
        "answer": "'Keep only the facts directly answering my question and remove extra details'",
        "explanation": "Adding a clear follow-up rule helps trim extra fluff."
    },
    {
        "id": 45,
        "question": "Which task is AI especially good at helping with?",
        "options": ["Brainstorming ideas, drafting outlines, explaining concepts, and practicing questions", "Physically assembling a desktop PC", "Cleaning dust off a fan", "Replacing a broken screen"],
        "answer": "Brainstorming ideas, drafting outlines, explaining concepts, and practicing questions",
        "explanation": "AI excels at text, idea generation, explanations, and study practice."
    },
    {
        "id": 46,
        "question": "What is a good habit when using AI to help write or edit something?",
        "options": ["Read through the result carefully and edit it in your own voice", "Submit it blindly without reading", "Copy someone else's private data into it", "Ignore obvious errors"],
        "answer": "Read through the result carefully and edit it in your own voice",
        "explanation": "Reviewing and editing in your own words keeps the work accurate and authentic."
    },
    {
        "id": 47,
        "question": "In context engineering, why might you paste a short checklist or rubric into your prompt?",
        "options": ["So the AI checks its response against the exact criteria you care about", "So the computer turns off", "So the image becomes black and white", "So the text scrolls sideways"],
        "answer": "So the AI checks its response against the exact criteria you care about",
        "explanation": "Giving criteria or a checklist helps the AI aim for what matters most."
    },
    {
        "id": 48,
        "question": "Which of these is a clear question to ask AI when learning a new word?",
        "options": [
            "What does the word 'algorithm' mean in simple terms, and give me 2 everyday examples?",
            "Word?",
            "Meaning.",
            "Help."
        ],
        "answer": "What does the word 'algorithm' mean in simple terms, and give me 2 everyday examples?",
        "explanation": "It names the exact word, asks for simple terms, and requests everyday examples."
    },
    {
        "id": 49,
        "question": "What does 'step-by-step' instructions in a prompt help with?",
        "options": ["Breaking a task or explanation into clear, ordered stages", "Making text invisible", "Turning off the speakers", "Deleting saved files"],
        "answer": "Breaking a task or explanation into clear, ordered stages",
        "explanation": "Asking for step-by-step output makes multi-part tasks easier to follow."
    },
    {
        "id": 50,
        "question": "What is the main goal of both prompt engineering and context engineering?",
        "options": ["To communicate clearly with AI so you get useful, accurate, and relevant results", "To make simple questions as confusing as possible", "To avoid thinking about what you need", "To break software"],
        "answer": "To communicate clearly with AI so you get useful, accurate, and relevant results",
        "explanation": "Clear instructions and helpful context make AI much more useful and accurate."
    }
]


def get_random_exam_questions(count: int = 20, seed_key: str | None = None) -> list[dict]:
    pool = list(EXAM_QUESTION_POOL)
    sample_size = min(count, len(pool))
    rng = random.Random(seed_key) if seed_key else random.Random()
    return rng.sample(pool, sample_size)