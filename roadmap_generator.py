
def generate_learning_roadmap(missing_skills):

    learning_resources = {

        "python": {
            "suggestion": "Learn Python fundamentals, functions, OOP and file handling.",
            "resource": "Python Official Tutorial",
            "url": "https://docs.python.org/3/tutorial/",
            "practice": "Write programs using lists, dictionaries and functions.",
            "project": "Build a Student Management System.",
            "priority": "High"
        },

        "sql": {
            "suggestion": "Learn SQL queries, joins, subqueries and database operations.",
            "resource": "SQLBolt",
            "url": "https://sqlbolt.com/",
            "practice": "Write queries to filter, sort and join tables.",
            "project": "Build a Student Database Management System.",
            "priority": "High"
        },

        "excel": {
            "suggestion": "Learn formulas, pivot tables, charts and data analysis.",
            "resource": "Microsoft Excel Training",
            "url": "https://support.microsoft.com/en-us/excel",
            "practice": "Analyse a sales dataset using formulas and charts.",
            "project": "Create a Monthly Sales Analysis Report.",
            "priority": "High"
        },

        "advanced excel": {
            "suggestion": "Learn advanced formulas, pivot tables and data automation.",
            "resource": "Microsoft Excel Training",
            "url": "https://support.microsoft.com/en-us/excel",
            "practice": "Use lookup formulas and pivot tables.",
            "project": "Create an Automated Business Report.",
            "priority": "Medium"
        },

        "power bi": {
            "suggestion": "Learn Power BI, Power Query, DAX and dashboard creation.",
            "resource": "Microsoft Power BI Learning",
            "url": "https://learn.microsoft.com/en-us/training/powerplatform/power-bi/",
            "practice": "Import a dataset and create interactive charts.",
            "project": "Build a Retail Sales Dashboard.",
            "priority": "High"
        },

        "tableau": {
            "suggestion": "Learn data visualization and interactive dashboard development.",
            "resource": "Tableau Learning",
            "url": "https://www.tableau.com/learn/training",
            "practice": "Create charts using a sample business dataset.",
            "project": "Build a Business Performance Dashboard.",
            "priority": "Medium"
        },

        "pandas": {
            "suggestion": "Learn data manipulation, filtering and DataFrame operations.",
            "resource": "Pandas Documentation",
            "url": "https://pandas.pydata.org/docs/",
            "practice": "Clean and analyse a CSV dataset.",
            "project": "Build a Student Performance Analysis.",
            "priority": "High"
        },

        "numpy": {
            "suggestion": "Learn arrays, mathematical operations and numerical computing.",
            "resource": "NumPy Documentation",
            "url": "https://numpy.org/learn/",
            "practice": "Perform calculations using NumPy arrays.",
            "project": "Create a Basic Statistical Analysis Tool.",
            "priority": "Medium"
        },

        "statistics": {
            "suggestion": "Study probability, distributions, averages and hypothesis testing.",
            "resource": "Khan Academy Statistics",
            "url": "https://www.khanacademy.org/math/statistics-probability",
            "practice": "Calculate mean, median, standard deviation and probability.",
            "project": "Perform Statistical Analysis on Student Results.",
            "priority": "High"
        },

        "data analysis": {
            "suggestion": "Learn data exploration, interpretation and analytical techniques.",
            "resource": "Kaggle Learn",
            "url": "https://www.kaggle.com/learn",
            "practice": "Explore a real-world dataset and identify trends.",
            "project": "Analyse a Public Transportation Dataset.",
            "priority": "High"
        },

        "data visualization": {
            "suggestion": "Learn how to communicate insights using charts and graphs.",
            "resource": "Matplotlib Tutorials",
            "url": "https://matplotlib.org/stable/tutorials/",
            "practice": "Create bar charts, line charts and histograms.",
            "project": "Build a Data Insights Dashboard.",
            "priority": "Medium"
        },

        "data cleaning": {
            "suggestion": "Learn missing-value handling, duplicate removal and data formatting.",
            "resource": "Pandas User Guide",
            "url": "https://pandas.pydata.org/docs/user_guide/",
            "practice": "Clean a dataset containing missing and duplicate values.",
            "project": "Create a Real-World Dataset Cleaning Pipeline.",
            "priority": "High"
        },

        "exploratory data analysis": {
            "suggestion": "Learn EDA techniques to understand patterns and relationships in data.",
            "resource": "Kaggle Learn",
            "url": "https://www.kaggle.com/learn",
            "practice": "Explore a dataset using summaries and visualizations.",
            "project": "Perform EDA on a Student Performance Dataset.",
            "priority": "High"
        },

        "machine learning": {
            "suggestion": "Study supervised learning, unsupervised learning and model evaluation.",
            "resource": "Scikit-learn Tutorials",
            "url": "https://scikit-learn.org/stable/tutorial/index.html",
            "practice": "Train and evaluate a simple prediction model.",
            "project": "Build a Student Performance Prediction System.",
            "priority": "High"
        },

        "scikit-learn": {
            "suggestion": "Learn preprocessing, model training and evaluation using Scikit-learn.",
            "resource": "Scikit-learn Documentation",
            "url": "https://scikit-learn.org/stable/",
            "practice": "Train a classification model.",
            "project": "Build a Customer Churn Prediction Model.",
            "priority": "Medium"
        },

        "tensorflow": {
            "suggestion": "Learn deep learning model development using TensorFlow.",
            "resource": "TensorFlow Tutorials",
            "url": "https://www.tensorflow.org/tutorials",
            "practice": "Train a basic neural network.",
            "project": "Build a Handwritten Digit Recognition System.",
            "priority": "Medium"
        },

        "pytorch": {
            "suggestion": "Learn tensors, neural networks and model training.",
            "resource": "PyTorch Tutorials",
            "url": "https://pytorch.org/tutorials/",
            "practice": "Build and train a basic neural network.",
            "project": "Create an Image Classification Model.",
            "priority": "Medium"
        },

        "deep learning": {
            "suggestion": "Study neural networks, backpropagation and deep learning architectures.",
            "resource": "DeepLearning.AI",
            "url": "https://www.deeplearning.ai/",
            "practice": "Build a simple neural network.",
            "project": "Develop an Image Classification System.",
            "priority": "High"
        },

        "nlp": {
            "suggestion": "Study text preprocessing, tokenization and language modelling.",
            "resource": "Hugging Face NLP Course",
            "url": "https://huggingface.co/learn/nlp-course/",
            "practice": "Perform text classification on sample sentences.",
            "project": "Build a Sentiment Analysis System.",
            "priority": "Medium"
        },

        "transformers": {
            "suggestion": "Understand attention mechanisms and transformer architectures.",
            "resource": "Hugging Face Documentation",
            "url": "https://huggingface.co/docs",
            "practice": "Experiment with a pretrained transformer model.",
            "project": "Build a Text Summarization Application.",
            "priority": "Medium"
        },

        "hugging face": {
            "suggestion": "Explore pretrained AI models and NLP libraries.",
            "resource": "Hugging Face Learn",
            "url": "https://huggingface.co/learn",
            "practice": "Use a pretrained model for text classification.",
            "project": "Create an AI Text Classification Tool.",
            "priority": "Medium"
        },

        "llm": {
            "suggestion": "Understand Large Language Models, prompting and model applications.",
            "resource": "Hugging Face LLM Course",
            "url": "https://huggingface.co/learn",
            "practice": "Experiment with prompts and an available language model.",
            "project": "Build an AI Question Answering Assistant.",
            "priority": "High"
        },

        "rag": {
            "suggestion": "Learn document retrieval, embeddings and Retrieval Augmented Generation.",
            "resource": "LangChain Documentation",
            "url": "https://docs.langchain.com/",
            "practice": "Retrieve relevant passages from a PDF.",
            "project": "Build a PDF Question Answering Chatbot.",
            "priority": "High"
        },

        "fastapi": {
            "suggestion": "Learn API development, routing and request handling.",
            "resource": "FastAPI Documentation",
            "url": "https://fastapi.tiangolo.com/tutorial/",
            "practice": "Create API endpoints for basic operations.",
            "project": "Build a Student Information API.",
            "priority": "Medium"
        },

        "apis": {
            "suggestion": "Understand REST APIs, HTTP methods and JSON data exchange.",
            "resource": "MDN Web Docs",
            "url": "https://developer.mozilla.org/en-US/docs/Web/HTTP",
            "practice": "Make API requests and process JSON responses.",
            "project": "Build a Weather Information Application using an API.",
            "priority": "Medium"
        },

        "docker": {
            "suggestion": "Learn containers, Docker images and container deployment.",
            "resource": "Docker Get Started",
            "url": "https://docs.docker.com/get-started/",
            "practice": "Containerize a simple Python application.",
            "project": "Deploy a Containerized Web Application.",
            "priority": "Medium"
        },

        "git": {
            "suggestion": "Learn version control, commits, branches and merging.",
            "resource": "Git Documentation",
            "url": "https://git-scm.com/doc",
            "practice": "Create a repository and practise Git commands.",
            "project": "Manage a Team-Based Coding Project using Git.",
            "priority": "Medium"
        },

        "github": {
            "suggestion": "Learn repositories, branches, pull requests and collaboration.",
            "resource": "GitHub Skills",
            "url": "https://skills.github.com/",
            "practice": "Upload a project and create a README.",
            "project": "Build and Maintain a Personal Project Portfolio.",
            "priority": "Medium"
        },

        "mongodb": {
            "suggestion": "Learn NoSQL databases, collections and document operations.",
            "resource": "MongoDB University",
            "url": "https://learn.mongodb.com/",
            "practice": "Create collections and perform CRUD operations.",
            "project": "Build a Student Records Database.",
            "priority": "Medium"
        },

        "mysql": {
            "suggestion": "Learn relational database design and MySQL queries.",
            "resource": "MySQL Documentation",
            "url": "https://dev.mysql.com/doc/",
            "practice": "Create tables and perform joins.",
            "project": "Build a Library Management Database.",
            "priority": "Medium"
        },

        "html": {
            "suggestion": "Learn webpage structure and semantic HTML elements.",
            "resource": "MDN HTML Guide",
            "url": "https://developer.mozilla.org/en-US/docs/Web/HTML",
            "practice": "Create a webpage with forms and sections.",
            "project": "Build a Personal Portfolio Website.",
            "priority": "High"
        },

        "css": {
            "suggestion": "Learn styling, layouts, flexbox and responsive design.",
            "resource": "MDN CSS Guide",
            "url": "https://developer.mozilla.org/en-US/docs/Web/CSS",
            "practice": "Style a responsive webpage.",
            "project": "Design a Responsive College Website.",
            "priority": "High"
        },

        "javascript": {
            "suggestion": "Learn JavaScript fundamentals, DOM manipulation and events.",
            "resource": "JavaScript Guide",
            "url": "https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide",
            "practice": "Create interactive webpage elements.",
            "project": "Build an Interactive To-Do List.",
            "priority": "High"
        },

        "react": {
            "suggestion": "Learn components, props, state and React hooks.",
            "resource": "React Documentation",
            "url": "https://react.dev/learn",
            "practice": "Create reusable React components.",
            "project": "Build a Student Dashboard.",
            "priority": "Medium"
        },

        "node.js": {
            "suggestion": "Learn server-side JavaScript and backend development.",
            "resource": "Node.js Documentation",
            "url": "https://nodejs.org/en/learn",
            "practice": "Create a basic HTTP server.",
            "project": "Build a REST API for a Student Portal.",
            "priority": "Medium"
        },

        "java": {
            "suggestion": "Learn Java fundamentals, OOP and exception handling.",
            "resource": "Dev.java",
            "url": "https://dev.java/learn/",
            "practice": "Practise classes, inheritance and collections.",
            "project": "Build a Library Management System.",
            "priority": "High"
        },

        "c++": {
            "suggestion": "Learn C++ programming, OOP and data structures.",
            "resource": "Learn C++",
            "url": "https://www.learncpp.com/",
            "practice": "Solve programming problems using arrays and classes.",
            "project": "Build a Student Record Management System.",
            "priority": "High"
        },

        "opencv": {
            "suggestion": "Learn image processing and computer vision techniques.",
            "resource": "OpenCV Tutorials",
            "url": "https://docs.opencv.org/",
            "practice": "Apply image filters and detect edges.",
            "project": "Build a Real-Time Object Detection Application.",
            "priority": "Medium"
        },

        "cnn": {
            "suggestion": "Study convolution, pooling and image classification.",
            "resource": "TensorFlow Tutorials",
            "url": "https://www.tensorflow.org/tutorials",
            "practice": "Train a CNN on an image dataset.",
            "project": "Build a Handwritten Digit Classifier.",
            "priority": "Medium"
        },

        "yolo": {
            "suggestion": "Learn real-time object detection and bounding boxes.",
            "resource": "Ultralytics Documentation",
            "url": "https://docs.ultralytics.com/",
            "practice": "Run object detection on sample images.",
            "project": "Build a Real-Time Object Detection System.",
            "priority": "Medium"
        },

        "aws": {
            "suggestion": "Learn cloud computing and AWS services.",
            "resource": "AWS Skill Builder",
            "url": "https://skillbuilder.aws/",
            "practice": "Explore basic cloud storage and compute services.",
            "project": "Deploy a Simple Web Application on AWS.",
            "priority": "Medium"
        },

        "microsoft azure": {
            "suggestion": "Learn cloud services and application deployment using Azure.",
            "resource": "Microsoft Learn Azure",
            "url": "https://learn.microsoft.com/en-us/training/azure/",
            "practice": "Explore Azure storage and compute services.",
            "project": "Deploy a Basic Cloud Application.",
            "priority": "Medium"
        },

        "kubernetes": {
            "suggestion": "Learn container orchestration and cluster management.",
            "resource": "Kubernetes Tutorials",
            "url": "https://kubernetes.io/docs/tutorials/",
            "practice": "Deploy a sample containerized application.",
            "project": "Deploy a Multi-Service Application.",
            "priority": "Medium"
        },

        "selenium": {
            "suggestion": "Learn browser automation and automated web testing.",
            "resource": "Selenium Documentation",
            "url": "https://www.selenium.dev/documentation/",
            "practice": "Automate a login and form-submission test.",
            "project": "Build an Automated Website Testing Suite.",
            "priority": "Medium"
        },

        "pytest": {
            "suggestion": "Learn Python testing, assertions and test fixtures.",
            "resource": "Pytest Documentation",
            "url": "https://docs.pytest.org/",
            "practice": "Write unit tests for Python functions.",
            "project": "Create an Automated Testing Suite.",
            "priority": "Medium"
        }
    }

    roadmap = []

    for skill in missing_skills:

        skill = str(skill).strip().lower()

        if not skill:
            continue

        details = learning_resources.get(skill)

        if details is None:

            details = {
                "suggestion": (
                    "Learn the fundamentals and practical applications of "
                    + skill + "."
                ),
                "resource": "Kaggle Learn",
                "url": "https://www.kaggle.com/learn",
                "practice": (
                    "Find a beginner exercise related to " + skill + "."
                ),
                "project": (
                    "Build a small practical project using " + skill + "."
                ),
                "priority": "Medium"
            }

        roadmap.append({
            "skill": skill,
            "suggestion": details["suggestion"],
            "resource": details["resource"],
            "url": details["url"],
            "practice": details["practice"],
            "project": details["project"],
            "priority": details["priority"]
        })

    return roadmap
