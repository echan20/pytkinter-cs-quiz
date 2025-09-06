from typing import TypedDict, List

class QuizQuestion(TypedDict):
    question: str
    answers: List[str]
    topic: str
    correctAnswerIndex: int

quiz_questions: List[QuizQuestion] = [
    # The structure and function of the processor
    {
        "question": "What is the function of the ALU in a CPU?",
        "answers": [
            "To fetch instructions from memory",
            "To perform arithmetic and logic operations",
            "To decode machine instructions",
            "To manage communication with I/O devices",
        ],
        "topic": "The structure and function of the processor",
        "correctAnswerIndex": 1,
    },
    {
        "question": "Which CPU component is responsible for fetching and decoding instructions?",
        "answers": [
            "Accumulator",
            "Control Unit",
            "Cache",
            "Arithmetic Logic Unit",
        ],
        "topic": "The structure and function of the processor",
        "correctAnswerIndex": 1,
    },

    # Input, output, and storage of a range of digital devices
    {
        "question": "Which of the following is an example of an input device?",
        "answers": ["Monitor", "Keyboard", "Printer", "Speaker"],
        "topic": "Input, output, and storage of a range of digital devices",
        "correctAnswerIndex": 1,
    },
    {
        "question": "What type of storage is typically non-volatile?",
        "answers": ["RAM", "Cache", "ROM", "Registers"],
        "topic": "Input, output, and storage of a range of digital devices",
        "correctAnswerIndex": 2,
    },

    # The components and functions and systems software
    {
        "question": "Which type of software directly manages hardware resources?",
        "answers": ["Utility software", "Operating system", "Middleware", "Application software"],
        "topic": "The components and functions and systems software",
        "correctAnswerIndex": 1,
    },
    {
        "question": "What is the main role of a device driver?",
        "answers": [
            "To compile code into machine language",
            "To allow the OS to communicate with hardware",
            "To provide graphical user interfaces",
            "To manage user accounts",
        ],
        "topic": "The components and functions and systems software",
        "correctAnswerIndex": 1,
    },

    # Compression, Encryption, and Hashing
    {
        "question": "Lossy compression is mainly used for which type of data?",
        "answers": ["Text files", "System software", "Multimedia files", "Databases"],
        "topic": "Compression, Encryption, and Hashing",
        "correctAnswerIndex": 2,
    },
    {
        "question": "Which of the following is NOT an encryption method?",
        "answers": ["AES", "RSA", "SHA-256", "DES"],
        "topic": "Compression, Encryption, and Hashing",
        "correctAnswerIndex": 2,
    },

    # Networks
    {
        "question": "Which topology connects all devices to a single central hub?",
        "answers": ["Bus", "Ring", "Mesh", "Star"],
        "topic": "Networks",
        "correctAnswerIndex": 3,
    },
    {
        "question": "What does the acronym ‘IP’ stand for in networking?",
        "answers": [
            "Internet Protocol",
            "Internal Processing",
            "Integrated Program",
            "Input Procedure",
        ],
        "topic": "Networks",
        "correctAnswerIndex": 0,
    },

    # Data Types and Data Structures
    {
        "question": "Which of the following is a non-primitive data structure?",
        "answers": ["Integer", "Boolean", "Array", "Character"],
        "topic": "Data Types and Data Structures",
        "correctAnswerIndex": 2,
    },
    {
        "question": "Which data type is best for storing True/False values?",
        "answers": ["Char", "Integer", "Boolean", "String"],
        "topic": "Data Types and Data Structures",
        "correctAnswerIndex": 2,
    },

    # Computational Thinking and Methods
    {
        "question": "Decomposing a problem means:",
        "answers": [
            "Breaking it into smaller, manageable parts",
            "Testing for errors in code",
            "Optimizing a solution",
            "Writing pseudocode",
        ],
        "topic": "Computational Thinking and Methods",
        "correctAnswerIndex": 0,
    },
    {
        "question": "Which of these is an example of abstraction?",
        "answers": [
            "Hiding the details of car engine mechanics when driving",
            "Dividing a program into modules",
            "Finding the most efficient algorithm",
            "Debugging a function",
        ],
        "topic": "Computational Thinking and Methods",
        "correctAnswerIndex": 0,
    },

    # Programming techniques
    {
        "question": "Which of these is an example of iteration?",
        "answers": [
            "Using an if-statement",
            "Declaring a variable",
            "Running a for-loop",
            "Defining a function",
        ],
        "topic": "Programming techniques",
        "correctAnswerIndex": 2,
    },
    {
        "question": "What is recursion in programming?",
        "answers": [
            "A loop inside another loop",
            "A function calling itself",
            "Reusing variables",
            "An infinite while loop",
        ],
        "topic": "Programming techniques",
        "correctAnswerIndex": 1,
    },
]
