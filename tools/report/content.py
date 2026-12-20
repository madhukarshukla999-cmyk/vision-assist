"""Text of Progress Report 1, written into the template structure.


"""

TITLE = "Vision-Assist: An AI-Based Wearable System for Indian Currency Recognition for the Visually Impaired"
SHORT_TITLE = "Vision-Assist"


def build(d):
    d.cover(
        TITLE,
        "Dr. Arpit Jain",
        [
            "Saurabh Shukla (2312140100057)",
            "Madhukar Shukla (2312140100030)",
            "Abhijeet Singh (2312140100001)",
            "Dhananjay Chaudhary (2312140100025)",
        ],
        "December 2026",
        [
            "Department of Computer Science & Engineering",
            "Maa Pateshwari Devi, Rajkiya Engineering College, Gonda",
            "Dr. A.P.J. Abdul Kalam Technical University",
        ],
    )
    d.toc()
    chapter_1_title(d)
    chapter_2_domain(d)
    chapter_3_problem(d)
    chapter_4_description(d)
    chapter_5_methodology(d)
    chapter_6_technologies(d)
    chapter_7_advantages(d)
    chapter_8_future(d)
    chapter_9_team(d)
    chapter_10_conclusion(d)
    chapter_11_references(d)


# ---------------------------------------------------------------- 1
def chapter_1_title(d):
    d.h1("1 Project Title")
    d.p(f"**{TITLE}**")
    d.p(
        "The title states the three main points of the work. **Vision-Assist** is the name of the "
        "system. **AI-based** means that a trained deep-learning model, not a fixed set of rules, "
        "decides which banknote is in front of the camera. **Wearable** means the camera and "
        "speaker are built into a pair of glasses, so the user does not have to hold or aim a phone. "
        "**Indian currency recognition for the visually impaired** names the task and the users."
    )
    d.h2("1.1 Purpose of this Report")
    d.p(
        "This is the first progress report of the project. The synopsis described what the team "
        "plans to build. This report describes what has been built so far, the results obtained, "
        "and the problems found while building it. Sections follow "
        "the department template so that each part can be compared directly with the synopsis."
    )
    d.h2("1.2 Reporting Period and Status at a Glance")
    d.table(
        ["Item", "Status"],
        [
            ["Reporting period", "Month 1 of 6 (requirement analysis, dataset protocol, baseline model)"],
            ["Synopsis", "Submitted and approved for development"],
            ["Source code repository", "Created on GitHub: github.com/madhukarshukla999-cmyk/vision-assist"],
            ["Baseline model", "Trained: 84.77% test accuracy (float), 83.53% after INT8 conversion"],
            ["Model file for Android", "Produced: 2.74 MB TensorFlow Lite INT8 file"],
            ["Unit tests", "16 automated tests written, all passing"],
            ["Android application", "Screen design and decision logic completed and tested"],
            ["Wearable hardware", "Components selected; pin connections, power design, firmware sequence and audio prompts defined"],
        ],
        widths=[1, 2],
        caption="Project status at the end of the reporting period",
    )


# ---------------------------------------------------------------- 2
def chapter_2_domain(d):
    d.h1("2 Domain")
    d.p(
        "The project belongs mainly to **Artificial Intelligence and Machine Learning**, in "
        "particular **Deep Learning** and **Computer Vision**. It also includes **Mobile Application "
        "Development (Android)**, **Assistive Technology** and a supporting **Embedded Systems** "
        "component. Each domain and its role in the project is described below."
    )
    d.table(
        ["Domain", "Role in Vision-Assist"],
        [
            ["Deep Learning", "A convolutional neural network (MobileNetV2) is trained to classify banknote images."],
            ["Computer Vision", "Images are captured, resized, normalised and augmented before classification."],
            ["Edge / On-device AI", "The trained model is compressed with INT8 quantisation so it runs offline on a phone."],
            ["Mobile Application (Android)", "A Kotlin app receives frames, runs the model and speaks the result."],
            ["Assistive Technology", "The whole design is for users who cannot see a screen: voice, buttons, TalkBack."],
            ["Embedded Systems", "An ESP32-S3 board with a camera in the glasses captures and sends images over Wi-Fi."],
        ],
        widths=[1, 2.4],
        caption="Domains covered by the project",
    )
    d.h2("2.1 Machine Learning and Deep Learning")
    d.p(
        "Machine learning is a way of building programs that learn a task from examples instead of "
        "being given explicit rules. For banknote recognition, writing rules by hand (for example, "
        "\u201cif the note is mostly purple it is \u20b9100\u201d) fails quickly, because colour changes with "
        "lighting, wear and camera quality. A machine-learning model is shown thousands of labelled "
        "photographs and adjusts its internal parameters until it can predict the label of a new photograph."
    )
    d.p(
        "Deep learning is the part of machine learning that uses neural networks with many layers. "
        "For images, the standard choice is a **convolutional neural network (CNN)**. Early layers of "
        "a CNN detect simple patterns such as edges and colour changes. Later layers combine them into "
        "complex patterns such as numerals, portraits and motifs. The last layer outputs one probability "
        "for each class."
    )
    d.h2("2.2 Computer Vision")
    d.p(
        "Computer vision covers everything that turns camera pixels into information. In this project "
        "it includes decoding JPEG frames, resizing them to 224 \u00d7 224 pixels, scaling pixel values to "
        "the range the network expects, and generating modified training images (augmentation) so the "
        "model copes with rotation, distance and lighting."
    )
    d.h2("2.3 Mobile and Edge AI")
    d.p(
        "The model must run on a mid-range Android phone without internet. This is called edge or "
        "on-device AI. It keeps photographs private, works in places with poor connectivity and avoids "
        "server costs. The price is that the model must be small and fast, which is why MobileNetV2 and "
        "INT8 quantisation were chosen."
    )
    d.h2("2.4 Assistive Technology")
    d.p(
        "Assistive technology is equipment or software that helps people with disabilities carry out "
        "everyday tasks. A good assistive product is accurate, quick, simple to operate without sight, "
        "affordable and does not draw unwanted attention. These requirements shaped the system design: "
        "a wearable form factor, voice and button input, spoken output and a strict rule that the system "
        "should ask the user to try again rather than announce an uncertain answer."
    )


# ---------------------------------------------------------------- 3
def chapter_3_problem(d):
    d.h1("3 Problem Statement")
    d.h2("3.1 Background")
    d.p(
        "According to the World Health Organization, at least 2.2 billion people worldwide have a near "
        "or distance vision impairment [12]. For a person who is blind or has low vision, handling cash "
        "is one of the most frequent daily tasks that depends on sight: paying a shopkeeper, checking "
        "change, paying for transport, or counting money at home. India still uses cash widely for small "
        "purchases, so the problem is felt every day."
    )
    d.p(
        "The Reserve Bank of India issues six banknote denominations that are in regular circulation and "
        "covered by this project: \u20b910, \u20b920, \u20b950, \u20b9100, \u20b9200 and \u20b9500 [11]. The notes differ in "
        "size, colour and printed motifs, and the Mahatma Gandhi (New) Series includes raised identification "
        "marks for touch. In practice these marks wear down quickly on circulated notes. Several "
        "denominations also have close sizes, so identifying them by touch alone is slow and error-prone."
    )
    d.h2("3.2 The Problem")
    d.p(
        "A visually impaired person currently has three options, and each has drawbacks:"
    )
    d.numbered(
        [
            "**Ask another person.** This depends on trust and exposes the user to deliberate short-changing.",
            "**Use touch and note size.** This is slow and unreliable for worn, folded or old-series notes.",
            "**Use a smartphone app.** The user has to take out the phone, open the app and aim the camera "
            "at the note with one hand while holding the note with the other. This is awkward to do without "
            "sight and draws attention in public.",
        ]
    )
    d.p(
        "The core technical challenge is to build a model that recognises INR notes accurately under real "
        "conditions (varied lighting, rotation, folding and wear), make it small enough to run offline on a "
        "mid-range phone within a strict time budget, and wrap it in a system that can be operated entirely "
        "without sight."
    )
    d.h2("3.3 Existing Solutions and Related Work")
    d.p(
        "Before starting development, existing approaches were reviewed to identify what the project should "
        "improve on."
    )
    d.table(
        ["Solution type", "Examples", "Strengths", "Limitations"],
        [
            [
                "Official mobile app",
                "RBI MANI (Mobile Aided Note Identifier) app",
                "Free, designed for INR, works offline after installation",
                "Phone must be held and aimed; not hands-free",
            ],
            [
                "General assistive apps",
                "Camera-based apps that read text and recognise objects",
                "Many functions in one app",
                "Currency support varies; still phone-in-hand",
            ],
            [
                "Commercial smart glasses",
                "Wearable camera devices for blind users",
                "Hands-free",
                "Very expensive for most Indian users",
            ],
            [
                "Standalone note readers",
                "Dedicated handheld devices",
                "Simple to use",
                "Extra device to carry; often foreign-currency focused",
            ],
            [
                "Academic CNN classifiers",
                "Transfer learning on public INR datasets",
                "High reported accuracy on clean images",
                "Usually evaluated on clean photos, not on a wearable camera",
            ],
        ],
        widths=[1.1, 1.4, 1.3, 1.6],
        caption="Comparison of existing currency recognition approaches",
    )
    d.p(
        "The review shows that recognising INR denominations with a phone is a solved problem in principle. "
        "The gap is the **interaction**: a hands-free, discreet and low-cost way to trigger recognition and "
        "hear the result privately. Vision-Assist addresses this gap by keeping the recognition on the phone "
        "and moving the camera, button and speaker into ordinary-looking glasses."
    )
    d.h2("3.4 Objectives")
    d.numbered(
        [
            "Build a labelled INR banknote dataset covering six denominations and a background (no note) class.",
            "Train a MobileNetV2 classifier with at least 95% test accuracy and at least 90% recall for every class.",
            "Convert the model to TensorFlow Lite INT8 with an accuracy drop of less than 1 percentage point.",
            "Develop an Android app that runs the model offline and speaks the result in English and Hindi.",
            "Provide hands-free operation through a wake word and a button on the glasses.",
            "Complete the loop from trigger to spoken answer in under three seconds.",
            "Test the complete system with visually impaired volunteers.",
        ]
    )
    d.h2("3.5 Progress Against Objectives")
    d.table(
        ["Objective", "Target", "Current result", "Status"],
        [
            ["Dataset", "6 notes + background", "13,467 public images, 7 classes", "Done (public data)"],
            ["Test accuracy", "\u2265 95%", "84.77%", "Not yet met"],
            ["Per-class recall", "\u2265 90% each", "2 of 7 classes \u2265 90%", "Not yet met"],
            ["INT8 accuracy drop", "< 1 point", "1.24 points", "Slightly over target"],
            ["Model size", "2\u20134 MB", "2.74 MB", "Met"],
            ["Spoken output on glasses", "Private audio", "WAV prompts in LittleFS, I2S amplifier", "Design done"],
            ["Hands-free trigger", "Button / wake word", "GPIO21 button with debounce", "Design done"],
        ],
        widths=[1.2, 1, 1.3, 1.3],
        caption="Status of each objective",
    )


# ---------------------------------------------------------------- 4
def chapter_4_description(d):
    d.h1("4 Project Description")
    d.p(
        "Vision-Assist is a software-centred assistive system. An Android smartphone is the compute hub "
        "and a pair of ordinary-looking glasses is a thin capture-and-audio peripheral. All recognition, "
        "decision-making and speech logic runs on the phone. The glasses only capture a photo on request, "
        "report button presses and play audio."
    )
    d.h2("System Overview")
    d.numbered(
        [
            "The user presses the button on the temple of the glasses or says the wake phrase \u201cVision, how many rupees?\u201d.",
            "The phone sends a capture request to the glasses over Wi-Fi.",
            "The glasses camera takes one JPEG photo and sends it to the phone.",
            "The app resizes the photo to 224 \u00d7 224 pixels and runs the TensorFlow Lite model.",
            "If the model\u2019s confidence is at or above the threshold, the app speaks the denomination, for example \u201cone hundred rupees\u201d.",
            "Otherwise it says \u201cCould not see clearly, please hold the note closer\u201d. If the model sees no note, it says so.",
        ]
    )
    d.figure("context", "Level-0 context diagram of Vision-Assist", 2.0)
    d.p(
        "The context diagram shows the system as a single process with two external entities. The "
        "**visually impaired user** gives a trigger (button press or wake word) and receives the spoken "
        "denomination. The **smart glasses** receive a capture request and return a JPEG frame."
    )
    d.figure("architecture", "System architecture: glasses, phone and offline training", 4.2)
    d.p(
        "The architecture diagram shows where each part runs. The glasses contain only the camera, button, "
        "speaker, battery and an ESP32-S3 that talks to the phone over Wi-Fi. The phone runs the wake-word "
        "engine, the controller, image pre-processing, the TFLite model, the decision logic and text-to-speech. "
        "Training happens once, offline, on Google Colab, and produces the model file that is copied into the app."
    )

    d.h2("4.1 Scope of the Work")
    d.h3("In scope")
    d.bullets(
        [
            "Collection and annotation of an INR banknote dataset for \u20b910, \u20b920, \u20b950, \u20b9100, \u20b9200 and "
            "\u20b9500, plus a background (no note) class. Old-series and new-series designs of \u20b910, \u20b920, \u20b950 "
            "and \u20b9100 are both included because both are legal tender.",
            "Design, training and evaluation of a MobileNetV2 transfer-learning classifier, with confusion-matrix "
            "analysis of visually similar pairs.",
            "Conversion to TensorFlow Lite with INT8 post-training quantisation and benchmarking on a phone.",
            "A native Android application in Kotlin that connects to the glasses, runs inference offline, applies "
            "the confidence rule and speaks the result in English and Hindi.",
            "An accessible voice layer: offline wake word, button fallback, debouncing and TalkBack support.",
            "ESP32-S3 firmware exposing a /capture endpoint and button events over Wi-Fi, and a 3D-printed frame.",
            "Unit, integration, system and user-acceptance testing, with a maintained defect log.",
        ]
    )
    d.h3("Out of scope (this phase)")
    d.bullets(
        [
            "Counterfeit or authenticity detection using UV or security features.",
            "Coins and the withdrawn \u20b92000 note.",
            "Foreign currencies such as USD and EUR.",
            "Custom PCB and commercial-grade enclosure.",
            "iOS version.",
            "LLM-based conversational assistant.",
        ]
    )
    d.h3("Change in scope since the synopsis")
    d.p(
        "One change was made during this period. The synopsis listed six denominations but did not mention "
        "that the older Mahatma Gandhi series notes of \u20b910, \u20b920, \u20b950 and \u20b9100 are still legal tender and "
        "look very different from the new series. A model trained only on new-series notes would fail on old "
        "ones. Both designs are now part of the dataset protocol. They share one label per denomination, so the "
        "number of output classes stays at seven."
    )

    d.h2("4.2 Project Modules")
    d.p(
        "The project is divided into seven modules. Modules 1 to 6 form the software and AI/ML core, and "
        "Module 7 is the supporting hardware peripheral. The table below shows each module and its progress "
        "during this period."
    )
    d.table(
        ["Module", "Purpose", "Work done this period", "Status"],
        [
            ["1. Data Collection & Augmentation", "Labelled INR dataset, 300+ images per class, augmentation",
             "Public datasets integrated (13,467 images); duplicate removal; label mapping; augmentation "
             "pipeline; collection protocol written", "In progress"],
            ["2. Model Training", "MobileNetV2 transfer learning, \u2265 95% accuracy",
             "Two-stage training pipeline built and run; baseline 84.77%", "Baseline done"],
            ["3. Optimisation & Conversion", "TFLite INT8, < 1% accuracy drop",
             "INT8 conversion with calibration data; 2.74 MB; 1.24-point drop", "Baseline done"],
            ["4. Android Application", "Fetch frame, run model, speak result",
             "Decision logic written and unit-tested in Python; screen design", "Design done"],
            ["5. Voice & Accessibility", "Wake word, button, TTS, TalkBack",
             "Requirements and design; button debounce defined", "Design done"],
            ["6. Testing & Evaluation", "Unit to user-acceptance testing",
             "16 unit tests; evaluation metrics; defect log updated", "In progress"],
            ["7. Wearable Capture Device", "ESP32-S3 glasses with camera and speaker",
             "Components selected; pin map, power and safety design, firmware sequence, LittleFS audio prompts", "Design done"],
        ],
        widths=[1.2, 1.3, 2.0, 0.8],
        caption="Project modules and progress",
    )
    module_details(d)


def module_details(d):
    d.h3("Module 1: Data Collection and Augmentation")
    d.p(
        "The purpose of this module is to provide enough correctly labelled images for the model to learn "
        "from. To start training without waiting for the team\u2019s own photographs, two public Kaggle datasets "
        "of Indian banknotes were combined. Code was written to read their folder structures, map folder names "
        "to the project\u2019s class labels, remove duplicate files and discard unreadable files. A data collection "
        "protocol was written for the team\u2019s own photographs (Section 5.3.4)."
    )
    d.h3("Module 2: Model Training")
    d.p(
        "A complete training pipeline was written as a Google Colab notebook. It loads the data, applies "
        "augmentation, builds a MobileNetV2 model with a new classification head, trains it in two stages and "
        "evaluates it on a held-out test set. The first baseline reached 84.77% test accuracy."
    )
    d.h3("Module 3: Model Optimisation and Conversion")
    d.p(
        "The trained model was exported and converted to a TensorFlow Lite file with full-integer (INT8) "
        "quantisation. The converted model is 2.74 MB and was re-evaluated on the same test set, where it "
        "scored 83.53%."
    )
    d.h3("Module 4: Android Application")
    d.p(
        "The decision logic of the app (confidence threshold, background class, fallback message) was written "
        "in Python and unit-tested, so the Kotlin version can be checked against it. The class order and spoken "
        "phrases are fixed in a labels file that is exported together with the model."
    )
    d.h3("Module 5: Voice Interaction and Accessibility Layer")
    d.p(
        "Requirements were finalised: an offline wake word (Picovoice Porcupine), a physical button fallback, "
        "speech output in English and Hindi, a debounce flag so the system does not re-trigger while speaking, "
        "and a single screen that is fully usable with TalkBack."
    )
    d.h3("Module 6: Testing and Evaluation")
    d.p(
        "Sixteen unit tests were written with pytest for the Python modules and all pass. The evaluation code "
        "in the notebook reports accuracy, precision, recall, the confusion matrix and the effect of the "
        "confidence threshold. The defect log was updated with issues found during this period (Section 5.12)."
    )
    d.h3("Module 7: Wearable Capture Device")
    d.p(
        "The hardware was designed in detail in this period. It uses an ESP32-S3-N16R8 board with an OV2640 camera, "
        "a MAX98357A I2S amplifier with an 8-ohm speaker, a push button on GPIO21, a white LED switched by a 2N7000 "
        "MOSFET on GPIO47, a 3.7 V 1000 mAh Li-ion cell with a TP4056 charger and a 5 V boost converter. Audio "
        "prompts are stored as WAV files in LittleFS. Details are given in Section 5.13."
    )


# ---------------------------------------------------------------- 5
def chapter_5_methodology(d):
    d.h1("5 Implementation Methodology")
    d.p(
        "The project follows an iterative, milestone-driven methodology. Each module is built and checked "
        "against a pass/fail milestone before the next one depends on it. The AI model is proven on a laptop "
        "and in Colab before hardware is introduced, which reduces schedule risk. This chapter describes the "
        "overall process and then each part of the work completed so far."
    )

    d.h2("5.1 Work Completed in this Period")
    d.table(
        ["Activity", "Outcome"],
        [
            ["Requirement analysis", "Requirements, scope and objectives fixed; old-series notes added to scope"],
            ["Repository setup", "GitHub repository with code, tests, notebook and documents"],
            ["Dataset protocol", "Rules for photographing notes, file naming and split by physical note"],
            ["Data pipeline", "Label mapping, duplicate removal, stratified 70/15/15 split, augmentation"],
            ["Baseline model", "MobileNetV2 trained in two stages; 84.77% test accuracy"],
            ["Model conversion", "TFLite INT8 model of 2.74 MB; 83.53% test accuracy"],
            ["Decision logic", "Confidence threshold of 0.90 chosen on validation data; logic unit-tested"],
            ["Hardware design", "Components, pin connections, power and safety rules, firmware sequence, audio prompts"],
        ],
        widths=[1.2, 3],
        caption="Work completed in this period",
    )
    d.p(
        "Work went further than planned on the ML side. The synopsis scheduled baseline training for Month 2, "
        "but a baseline was trained in Month 1 using public data. This gives an early measurement of how hard "
        "the problem is and shows which classes are weakest."
    )

    d.h2("5.2 Information Flow and Design Diagrams")
    d.p(
        "The information flow of the complete system is: button press or wake word \u2192 phone requests capture "
        "\u2192 glasses return JPEG over Wi-Fi \u2192 pre-processing to 224 \u00d7 224 RGB \u2192 TFLite MobileNetV2 inference "
        "\u2192 confidence check \u2192 Android TTS speaks the denomination or a fallback message \u2192 audio on the "
        "glasses speaker."
    )
    d.figure("dfd", "Level-1 data flow diagram", 3.4)
    d.p(
        "The Level-1 DFD breaks the system into five processes: 1.0 Capture Frame, 2.0 Pre-process Image, "
        "3.0 Run TFLite Inference, 4.0 Confidence Check and 5.0 Speak Result. The only data store is D1, the "
        "TFLite model file, which process 3.0 reads. The baseline model produced in this period is the first "
        "version of D1."
    )
    d.figure("usecase", "Use case diagram", 3.8)
    d.p(
        "The use case diagram has two actors: the visually impaired user and the smart glasses. The main use "
        "case, Trigger Recognition, includes Capture Currency Image, which includes Classify Denomination, which "
        "includes Announce Result. Handle Low Confidence Fallback extends Classify Denomination. The user can "
        "also Configure Settings such as language and volume."
    )
    d.figure("flowchart", "End-to-end recognition flowchart", 8.2)
    d.p(
        "The flowchart adds the error paths. If the Wi-Fi connection is lost, the app reconnects and tells the "
        "user. After inference, the confidence check chooses between speaking the denomination and the fallback "
        "message. In this period the confidence check was implemented and tested in Python (Section 5.8)."
    )

    dataset_section(d)
    preprocessing_section(d)
    model_section(d)
    training_section(d)
    results_section(d)
    threshold_section(d)
    quantisation_section(d)
    software_section(d)
    testing_section(d)
    defect_section(d)
    hardware_section(d)


def dataset_section(d):
    d.h2("5.3 Dataset")
    d.h3("5.3.1 Sources")
    d.p(
        "Two public datasets from Kaggle were used for the baseline: omkarshinde23/indian-currency-notes [14] "
        "and abhaysharma01702/indian-currency-dataset [15]. They were downloaded inside Colab with the kagglehub "
        "library. The second dataset contains an \u201cinvalid\u201d class of images without a valid note, which "
        "was mapped to the project\u2019s background class."
    )
    d.h3("5.3.2 Label Mapping")
    d.p(
        "Public datasets name their folders differently, for example \u201c100\u201d, \u201cRs_100\u201d, "
        "\u201cTwenty\u201d or \u201cinvalid\u201d. A function folder_to_label() converts any of these into one of the "
        "seven class names, or skips the folder if it is not a class the project uses. Two rules were important:"
    )
    d.bullets(
        [
            "Numbers are matched as whole numbers, so a folder named \u201c100\u201d is never read as \u201c10\u201d.",
            "Folders for coins (\u20b91, \u20b92, \u20b95), the withdrawn \u20b92000 note and names such as \u201ctrain\u201d or "
            "\u201ctest\u201d are skipped. The label is taken from the nearest parent folder that matches a class.",
        ]
    )
    d.table(
        ["Index", "Class", "Spoken output"],
        [
            ["0", "background", "\u201cNo note found, please hold a note in front of the glasses\u201d"],
            ["1", "10", "\u201cten rupees\u201d"],
            ["2", "20", "\u201ctwenty rupees\u201d"],
            ["3", "50", "\u201cfifty rupees\u201d"],
            ["4", "100", "\u201cone hundred rupees\u201d"],
            ["5", "200", "\u201ctwo hundred rupees\u201d"],
            ["6", "500", "\u201cfive hundred rupees\u201d"],
        ],
        widths=[0.6, 1, 3],
        caption="Class indices and spoken output",
    )
    d.h3("5.3.3 Cleaning and Class Distribution")
    d.p(
        "Two cleaning steps were applied. First, exact duplicate files were removed by comparing an MD5 hash of "
        "each file\u2019s bytes. If the same photo were in both the training and test sets, the model would be "
        "tested on an image it had already seen and the score would be inflated. This problem is called **data "
        "leakage**. Second, every file was test-decoded with TensorFlow and any file that could not be read was "
        "skipped, so one broken file could not stop training. After cleaning, 13,467 images remained."
    )
    d.table(
        ["Class", "Images", "Share", "Train", "Validation", "Test"],
        [
            ["background", "1,977", "14.7%", "1,383", "297", "297"],
            ["\u20b910", "1,857", "13.8%", "1,299", "279", "279"],
            ["\u20b920", "1,571", "11.7%", "1,099", "236", "236"],
            ["\u20b950", "1,431", "10.6%", "1,001", "215", "215"],
            ["\u20b9100", "4,405", "32.7%", "3,083", "661", "661"],
            ["\u20b9200", "1,032", "7.7%", "722", "155", "155"],
            ["\u20b9500", "1,194", "8.9%", "836", "179", "179"],
            ["**Total**", "**13,467**", "100%", "**9,423**", "**2,022**", "**2,022**"],
        ],
        caption="Images per class and per split after cleaning",
    )
    d.figure("class_counts", "Number of images per class, split into training, validation and test", 3.0)
    d.p(
        "The data is imbalanced. \u20b9100 has 4,405 images, about one third of the total, while \u20b9200 has only "
        "1,032. Without correction, the model would see \u20b9100 four times as often as \u20b9200 and would be biased "
        "towards predicting \u20b9100. Section 5.6 explains how class weights correct for this."
    )
    d.h3("5.3.4 Data Collection Protocol for the Team\u2019s Own Dataset")
    d.p(
        "Public images are mostly clean photographs taken with phone cameras. The final system will see images "
        "from a low-cost camera on the user\u2019s face, often of folded notes held in a hand. A protocol was "
        "written so that the team\u2019s own photographs cover these conditions consistently."
    )
    d.table(
        ["Condition", "Variations to capture"],
        [
            ["Side", "Front and back"],
            ["Orientation", "Upright, upside down, tilted"],
            ["Distance", "About 15 cm, 30 cm and 50 cm (hand-to-glasses distance)"],
            ["Note state", "Flat, folded in half, crumpled, partly covered by fingers"],
            ["Lighting", "Daylight, tube light, dim room, outdoor shade"],
            ["Background", "Plain table, cluttered table, hand only, shop counter"],
            ["Design", "Old and new series for \u20b910, \u20b920, \u20b950 and \u20b9100"],
        ],
        widths=[1, 3],
        caption="Conditions covered by the data collection protocol",
    )
    d.p(
        "The target is at least 300 photographs per class from at least 15 different physical notes per class. "
        "Each file is named class/noteID_person_number.jpg, for example 100/N100-07_saurabh_03.jpg. The note ID "
        "identifies the physical note. All photographs of one physical note are placed in the same split "
        "(train, validation or test). This prevents the leakage that can happen when several photos of the same "
        "note are spread across splits."
    )
    d.h3("5.3.5 Splitting the Data")
    d.p(
        "The cleaned images were split into 70% training, 15% validation and 15% test. The split is "
        "**stratified**: each class is split separately, so every set has the same class proportions. A fixed "
        "random seed (42) makes the split identical in every run, so results from different experiments can be "
        "compared fairly."
    )
    d.table(
        ["Set", "Images", "Used for"],
        [
            ["Training", "9,423", "Updating the model\u2019s weights"],
            ["Validation", "2,022", "Monitoring training, early stopping and choosing the confidence threshold"],
            ["Test", "2,022", "Final, one-time measurement of accuracy. Never used for any decision."],
        ],
        widths=[0.8, 0.7, 3],
        caption="Purpose of each data split",
    )


def preprocessing_section(d):
    d.h2("5.4 Pre-processing and Augmentation")
    d.h3("5.4.1 Input Pipeline")
    d.p(
        "Images are loaded with the tf.data API. Each file is decoded to three colour channels, resized to "
        "224 \u00d7 224 pixels and stored as 8-bit integers in memory (cached) to reduce memory use by a factor of "
        "four compared with 32-bit floats. Images are grouped into batches of 32 and converted to 32-bit floats "
        "with values from 0 to 255. Each image is therefore an array of 224 \u00d7 224 \u00d7 3 = 150,528 numbers."
    )
    d.p(
        "Scaling to the range the network expects is done by a Rescaling layer inside the model, so the Android "
        "app can pass raw pixel values. The scaling is:"
    )
    d.eq("x' = x / 127.5 \u2212 1,    so pixel values 0\u2026255 become \u22121\u20261")
    d.h3("5.4.2 Augmentation")
    d.p(
        "Augmentation applies random changes to each training image every time it is used. The model never sees "
        "exactly the same image twice, so it has to learn the features of each note instead of memorising "
        "individual photographs. Memorising training images instead of learning general features is called "
        "**overfitting**. Augmentation is applied only to training images. Validation and test images are left "
        "unchanged so that they measure real performance."
    )
    d.table(
        ["Transformation", "Setting", "Real-world condition it imitates"],
        [
            ["Random rotation", "Up to \u00b1180\u00b0", "Note held at any angle or upside down"],
            ["Random zoom", "\u00b120%", "Note held closer or further away"],
            ["Random translation", "\u00b110% horizontally and vertically", "Note not centred in the frame"],
            ["Random brightness", "\u00b130%", "Bright sunlight or a dim room"],
            ["Random contrast", "\u00b130%", "Haze, glare or a low-quality camera"],
            ["Clipping", "Values kept within 0\u2026255", "Keeps pixels valid after the changes"],
        ],
        widths=[1.1, 1.2, 2],
        caption="Augmentation applied to training images",
    )
    d.p(
        "Horizontal and vertical mirror flips were deliberately not used. A real banknote is never seen in "
        "mirror image, and mirrored numerals and text could teach the model features that never occur."
    )
    d.figure("augmentation", "Augmentation types (schematic illustration, not dataset images)", 1.8)


def model_section(d):
    d.h2("5.5 Model Architecture")
    d.h3("5.5.1 Why Transfer Learning")
    d.p(
        "Training a CNN from scratch needs millions of labelled images and a lot of computing time. This project "
        "has about 13,000 images. **Transfer learning** solves this by starting from a network already trained on "
        "a large dataset. MobileNetV2 was trained by Google on ImageNet, which has about 1.28 million training "
        "images in 1,000 categories [16]. Its layers already detect general visual features such as edges, "
        "textures and shapes. We keep these layers, remove the original 1,000-class output layer and add a new "
        "output layer for our seven classes."
    )
    d.h3("5.5.2 Why MobileNetV2")
    d.p(
        "MobileNetV2 [1] was designed for phones. It reaches about 72% top-1 accuracy on ImageNet with about "
        "3.4 million parameters and about 300 million multiply-add operations per image. Larger networks such as "
        "ResNet-50 have about 25 million parameters. Its efficiency comes from two ideas:"
    )
    d.bullets(
        [
            "**Depthwise separable convolution** [17]. A normal 3 \u00d7 3 convolution filters and combines all "
            "channels in one step. A depthwise separable convolution first filters each channel separately "
            "(depthwise) and then combines channels with a 1 \u00d7 1 convolution (pointwise). For 3 \u00d7 3 kernels "
            "this needs roughly 8 to 9 times fewer calculations.",
            "**Inverted residual blocks with linear bottlenecks.** Each block expands a small number of channels "
            "by a factor of 6 with a 1 \u00d7 1 convolution, filters them with a 3 \u00d7 3 depthwise convolution and "
            "projects them back to a small number of channels without a non-linearity. A shortcut connection adds "
            "the input to the output when their sizes match, which helps training.",
        ]
    )
    d.figure("inverted_residual", "MobileNetV2 inverted residual block", 1.7)
    d.p("The computation saving of a depthwise separable convolution compared with a standard convolution is:")
    d.eq("(D\u2096\u00b2\u00b7M\u00b7D\u2093\u00b2 + M\u00b7N\u00b7D\u2093\u00b2) / (D\u2096\u00b2\u00b7M\u00b7N\u00b7D\u2093\u00b2) = 1/N + 1/D\u2096\u00b2")
    d.p(
        "Here D\u2096 is the kernel size (3), M and N are the input and output channels and D\u2093 is the feature map "
        "size. With D\u2096 = 3 and a typical N of 64 or more, the ratio is about 1/8 to 1/9."
    )
    d.h3("5.5.3 Vision-Assist Model")
    d.figure("model", "Vision-Assist model architecture", 1.6)
    d.table(
        ["Layer", "Output shape", "Parameters", "Trainable in stage 1"],
        [
            ["Input (raw RGB pixels 0\u2026255)", "224 \u00d7 224 \u00d7 3", "0", "\u2013"],
            ["Rescaling (\u00f7127.5, \u22121)", "224 \u00d7 224 \u00d7 3", "0", "\u2013"],
            ["MobileNetV2 base (ImageNet weights, no top)", "7 \u00d7 7 \u00d7 1280", "2,257,984", "No (frozen)"],
            ["Global Average Pooling", "1280", "0", "\u2013"],
            ["Dropout (rate 0.3)", "1280", "0", "\u2013"],
            ["Dense, softmax", "7", "8,967", "Yes"],
            ["**Total**", "", "**2,266,951**", "**8,967 trainable**"],
        ],
        widths=[2.2, 1.2, 1, 1.1],
        caption="Layers of the Vision-Assist model",
    )
    d.p(
        "**Global average pooling** turns each of the 1,280 feature maps of size 7 \u00d7 7 into one number by "
        "averaging, giving a vector of 1,280 features. **Dropout** randomly sets 30% of those features to zero "
        "during training, which stops the output layer depending too much on any single feature. The **dense "
        "layer** has 1,280 \u00d7 7 weights plus 7 biases, which gives 8,967 parameters. Its **softmax** activation "
        "converts the seven raw scores z into probabilities that add up to 1:"
    )
    d.eq("p\u1d62 = e^{z\u1d62} / \u03a3\u2c7c e^{z\u2c7c}")


def training_section(d):
    d.h2("5.6 Training Procedure")
    d.p(
        "Training follows the freeze-train-unfreeze-fine-tune method from the TensorFlow transfer learning "
        "guide [3]. The full pipeline from raw data to the phone model is shown below."
    )
    d.figure("pipeline", "Training and conversion pipeline", 1.9)
    d.h3("5.6.1 Stage 1: Training the New Head")
    d.p(
        "The MobileNetV2 base is frozen and only the new dense layer learns. The new layer starts with random "
        "weights. If the base were unfrozen at this point, the large random errors would flow back into the "
        "pre-trained layers and damage them."
    )
    d.h3("5.6.2 Stage 2: Fine-tuning")
    d.p(
        "The last 30 layers of MobileNetV2 are unfrozen so they can adapt to banknote-specific details such as "
        "numerals, colours and the position of the portrait. The learning rate is reduced 100 times to 0.00001. "
        "Large updates would erase the useful ImageNet features, a problem known as catastrophic forgetting. The "
        "batch normalisation layers are kept in inference mode during fine-tuning, as recommended in [3]."
    )
    d.h3("5.6.3 Loss Function and Class Weights")
    d.p(
        "The model is trained to minimise **sparse categorical cross-entropy**. For one image with true class y, "
        "the loss is small when the model gives a high probability to the correct class and large when it does "
        "not. With class weights the loss is:"
    )
    d.eq("L = \u2212 w(y) \u00b7 log p(y)")
    d.p(
        "The weight of class c is computed from the number of training images n(c) in that class, the total number of training "
        "images N and the number of classes K:"
    )
    d.eq("w(c) = N / (K \u00b7 n(c))")
    d.table(
        ["Class", "Training images", "Class weight"],
        [
            ["background", "1,383", "0.97"],
            ["\u20b910", "1,299", "1.04"],
            ["\u20b920", "1,099", "1.22"],
            ["\u20b950", "1,001", "1.34"],
            ["\u20b9100", "3,083", "0.44"],
            ["\u20b9200", "722", "1.86"],
            ["\u20b9500", "836", "1.61"],
        ],
        widths=[1, 1, 1],
        caption="Class weights used in training",
    )
    d.p(
        "A mistake on a \u20b9200 image therefore counts about four times as much as a mistake on a \u20b9100 image, "
        "which balances the effect of \u20b9100 having more images."
    )
    d.h3("5.6.4 Optimiser and Early Stopping")
    d.p(
        "The **Adam** optimiser [18] updates the weights after every batch. Adam keeps a running average of past "
        "gradients and their squares and uses them to choose a suitable step size for each weight. **Early "
        "stopping** watches the validation loss after each epoch. If it does not improve for three epochs, "
        "training stops and the weights from the best epoch are restored."
    )
    d.h3("5.6.5 Hyperparameters")
    d.table(
        ["Hyperparameter", "Stage 1 (frozen)", "Stage 2 (fine-tune)"],
        [
            ["Optimiser", "Adam", "Adam"],
            ["Learning rate", "0.001", "0.00001"],
            ["Maximum epochs", "10", "8"],
            ["Epochs actually run", "10", "8"],
            ["Batch size", "32", "32"],
            ["Trainable layers", "Dense head only", "Head + last 30 MobileNetV2 layers"],
            ["Dropout", "0.3", "0.3"],
            ["Early stopping", "val_loss, patience 3, restore best", "val_loss, patience 3, restore best"],
            ["Input size", "224 \u00d7 224 \u00d7 3", "224 \u00d7 224 \u00d7 3"],
            ["Hardware", "Google Colab, NVIDIA T4 GPU", "Google Colab, NVIDIA T4 GPU"],
        ],
        widths=[1.2, 1.4, 1.6],
        caption="Training hyperparameters",
    )


def results_section(d):
    d.h2("5.7 Evaluation and Baseline Results")
    d.h3("5.7.1 Evaluation Metrics")
    d.p(
        "The model was evaluated once on the 2,022 test images, which were never used for training or for any "
        "decision. In the formulas below, TP, FP and FN are true positives, false positives and false negatives "
        "for one class."
    )
    d.eq("Accuracy = correct predictions / all predictions")
    d.eq("Precision = TP / (TP + FP)        Recall = TP / (TP + FN)")
    d.eq("F1 = 2 \u00b7 Precision \u00b7 Recall / (Precision + Recall)")
    d.p(
        "For this project **recall** matters most. Low recall for \u20b9500 means that real \u20b9500 notes are often "
        "called something else, which is exactly the mistake that leads to a user being short-changed. The "
        "synopsis therefore sets a target of at least 90% recall for every class."
    )
    d.h3("5.7.2 Overall Results")
    d.table(
        ["Measure", "Result", "Target"],
        [
            ["Test accuracy, Keras float model", "84.77% (about 1,714 of 2,022 correct)", "\u2265 95%"],
            ["Test accuracy, TFLite INT8 model", "83.53%", "\u2013"],
            ["Accuracy drop from quantisation", "1.24 percentage points", "< 1 point"],
            ["TFLite INT8 model size", "2.74 MB", "2\u20134 MB"],
            ["Confidence threshold (chosen on validation set)", "0.90", "\u2013"],
            ["TensorFlow version", "2.22.0", "\u2013"],
        ],
        widths=[2, 1.6, 0.8],
        caption="Baseline results on the test set",
    )
    d.h3("5.7.3 Per-class Results")
    d.table(
        ["Class", "Test images", "Recall", "Correct (approx.)", "Meets 90%?"],
        [
            ["background", "297", "93.27%", "277", "Yes"],
            ["\u20b910", "279", "80.29%", "224", "No"],
            ["\u20b920", "236", "86.86%", "205", "No"],
            ["\u20b950", "215", "67.91%", "146", "No"],
            ["\u20b9100", "661", "85.33%", "564", "No"],
            ["\u20b9200", "155", "92.90%", "144", "Yes"],
            ["\u20b9500", "179", "86.03%", "154", "No"],
        ],
        caption="Per-class recall on the test set",
    )
    d.figure("recall", "Per-class recall on the test set compared with the 90% target", 2.9)
    d.h3("5.7.4 Analysis")
    d.bullets(
        [
            "**The complete pipeline works.** Raw images go in and a 2.74 MB model file for Android comes out. "
            "Every later improvement can reuse this pipeline.",
            "**The model is under-trained.** Both stages ran for their maximum number of epochs (10 and 8). Early "
            "stopping never triggered, which means the validation loss was still improving when training ended.",
            "**\u20b950 is the weakest class** at 67.91% recall, about 69 of 215 test images misclassified.",
            "**\u20b9200 and \u20b9500 are not the main problem.** The synopsis expected these two notes to be confused "
            "because of similar colour tones. In fact \u20b9200 has the highest recall of all notes (92.90%).",
            "**\u20b9100 recall (85.33%) is lower than expected** for the class with the most images. Class weights "
            "reduce its influence on training, and its old and new designs look very different, which makes it "
            "a varied class.",
            "**Background recall is high (93.27%).** The model is good at saying that no note is present, which is "
            "important for avoiding false announcements.",
        ]
    )
    d.h3("5.7.5 Limitations of the Baseline")
    d.bullets(
        [
            "Public datasets often contain several photographs of the same physical note. Only exact duplicate files "
            "were removed, so near-identical photos may appear in both training and test sets. The real accuracy "
            "on new notes is likely to be lower than measured.",
            "The images are mostly clean phone-camera photographs, not images from the OV2640 camera in the glasses.",
            "Old-series and new-series notes are not labelled separately in the public data, so the results cannot "
            "be broken down by design.",
            "Only one training run has been made, so the effect of random variation between runs is unknown.",
        ]
    )


def threshold_section(d):
    d.h2("5.8 Confidence Threshold and Decision Logic")
    d.p(
        "The app speaks a denomination only when the highest class probability is at or above a threshold. "
        "Otherwise it asks the user to try again. Choosing the threshold is a trade-off:"
    )
    d.bullets(
        [
            "A **higher threshold** gives fewer wrong answers but more \u201cplease try again\u201d messages.",
            "A **lower threshold** gives fewer retries but more wrong answers.",
        ]
    )
    d.p(
        "For a blind user, a confidently wrong \u201cfive hundred rupees\u201d is much worse than a retry. The synopsis "
        "proposed a fixed threshold of 0.85. Instead of guessing, thresholds from 0.50 to 0.95 were evaluated on "
        "the **validation set**, and the lowest threshold at which wrong spoken answers stayed at or below 1% of "
        "all images was selected. The result was **0.90**. Using the validation set for this choice keeps the "
        "test set untouched."
    )
    d.p("The decision logic was implemented as a separate, tested module so the Android app can copy it exactly:")
    d.code(
        '''
def decide(probabilities, threshold=0.85):
    if len(probabilities) != len(CLASS_NAMES):
        raise ValueError("expected one probability per class")
    best = max(range(len(probabilities)), key=lambda i: probabilities[i])
    confidence = float(probabilities[best])
    label = CLASS_NAMES[best]
    if confidence < threshold:
        return FALLBACK_MESSAGE        # "Could not see clearly, please hold the note closer"
    if label == "background":
        return NO_NOTE_MESSAGE         # "No note found, ..."
    return SPOKEN_EN[label]            # e.g. "one hundred rupees"
'''
    )
    d.caption("Figure", "Decision logic (src/decision.py)")


def quantisation_section(d):
    d.h2("5.9 Model Optimisation: TensorFlow Lite INT8")
    d.h3("5.9.1 What Quantisation Does")
    d.p(
        "The trained Keras model stores each weight as a 32-bit floating-point number. **INT8 quantisation** "
        "stores weights and activations as 8-bit integers instead, following the scheme of Jacob et al. [2]. Each "
        "real value r is represented by an integer q with a scale S and a zero point Z:"
    )
    d.eq("r = S \u00b7 (q \u2212 Z)")
    d.figure("quantisation", "Mapping of floating-point values to 8-bit integers", 1.9)
    d.p(
        "This makes the model about four times smaller and lets phone processors use fast integer arithmetic. "
        "To choose S and Z for each layer, the converter needs to see typical input data. This is called the "
        "**representative dataset**. Ten batches of 32 unaugmented training images (320 images) were used."
    )
    d.h3("5.9.2 Conversion Settings")
    d.table(
        ["Setting", "Value", "Reason"],
        [
            ["Export format", "TensorFlow SavedModel, then TFLite converter", "Reliable conversion path for Keras 3 models"],
            ["Optimisation", "tf.lite.Optimize.DEFAULT", "Enables quantisation"],
            ["Supported ops", "TFLITE_BUILTINS_INT8", "Full-integer model for phone accelerators"],
            ["Input type", "uint8 (raw pixels 0\u2026255)", "The app can pass camera pixels directly"],
            ["Output type", "uint8 (de-quantised in the app)", "Consistent integer interface"],
            ["Calibration data", "320 training images", "Sets scales and zero points"],
        ],
        widths=[1, 1.6, 1.8],
        caption="TensorFlow Lite conversion settings",
    )
    d.h3("5.9.3 Results")
    d.p(
        "The INT8 model is 2.74 MB, within the 2\u20134 MB target. Its test accuracy is 83.53%, 1.24 percentage "
        "points below the float model. This is slightly over the 1-point target and is recorded "
        "as defect D-008."
    )


def software_section(d):
    d.h2("5.10 Software Implementation")
    d.h3("5.10.1 Repository Structure")
    d.p(
        "All code is kept in a Git repository on GitHub so the team can work in parallel and every change is "
        "recorded. Changes are proposed through pull requests and reviewed before merging."
    )
    d.table(
        ["Path", "Contents"],
        [
            ["src/labels.py", "Class list, spoken text and folder-name-to-label mapping"],
            ["src/dataset.py", "Finding images, duplicate removal, stratified split, class counts"],
            ["src/decision.py", "Confidence-threshold decision logic"],
            ["tests/test_core.py", "16 automated unit tests (pytest)"],
            ["notebooks/01_train_baseline.ipynb", "Colab notebook: data \u2192 training \u2192 evaluation \u2192 TFLite"],
            ["tools/build_notebook.py", "Regenerates the notebook from src/ so code and notebook never differ"],
            ["docs/data_collection_protocol.md", "Rules for photographing the team\u2019s own dataset"],
        ],
        widths=[1.5, 2.5],
        caption="Repository structure",
    )
    d.p(
        "The Colab notebook does not contain its own copy of the data-handling code. It is generated by a script "
        "that copies the tested files from src/ into the notebook. This guarantees that the code used for training "
        "is the same code that the unit tests check."
    )
    d.h3("5.10.2 Key Code: Duplicate Removal")
    d.code(
        '''
def remove_duplicates(items):
    seen, kept = set(), []
    for path, label in items:
        digest = hashlib.md5(Path(path).read_bytes()).hexdigest()
        if digest in seen:
            continue                 # same bytes as an earlier file: drop it
        seen.add(digest)
        kept.append((path, label))
    return kept, len(items) - len(kept)
'''
    )
    d.caption("Figure", "Duplicate removal (src/dataset.py)")
    d.h3("5.10.3 Key Code: Stratified Split")
    d.code(
        '''
def split_items(items, val_fraction=0.15, test_fraction=0.15, seed=42):
    rng = random.Random(seed)
    by_label = {}
    for path, label in items:
        by_label.setdefault(label, []).append(path)
    splits = {"train": [], "val": [], "test": []}
    for label in sorted(by_label):
        paths = sorted(by_label[label]); rng.shuffle(paths)
        n_test = round(len(paths) * test_fraction)
        n_val = round(len(paths) * val_fraction)
        splits["test"] += [(p, label) for p in paths[:n_test]]
        splits["val"] += [(p, label) for p in paths[n_test:n_test + n_val]]
        splits["train"] += [(p, label) for p in paths[n_test + n_val:]]
    return splits
'''
    )
    d.caption("Figure", "Stratified train/validation/test split (src/dataset.py)")
    d.h3("5.10.4 Key Code: Model Definition")
    d.code(
        '''
base = tf.keras.applications.MobileNetV2(
    input_shape=(224, 224, 3), include_top=False, weights="imagenet")
base.trainable = False
inputs = tf.keras.Input(shape=(224, 224, 3))
x = tf.keras.layers.Rescaling(1 / 127.5, offset=-1)(inputs)
x = base(x, training=False)
x = tf.keras.layers.GlobalAveragePooling2D()(x)
x = tf.keras.layers.Dropout(0.3)(x)
outputs = tf.keras.layers.Dense(7, activation="softmax")(x)
model = tf.keras.Model(inputs, outputs)
'''
    )
    d.caption("Figure", "Model definition (notebook, Step 5)")


def testing_section(d):
    d.h2("5.11 Testing")
    d.h3("5.11.1 Testing Carried Out")
    d.table(
        ["Level", "What was tested", "Tool", "Result"],
        [
            ["Unit", "Label mapping, dataset loader, split, duplicate removal, decision logic", "pytest", "16 tests, all pass"],
            ["Data checks", "Every image test-decoded; duplicates removed; split disjoint and repeatable", "TensorFlow, hashlib", "13,467 usable images"],
            ["Model evaluation", "Accuracy, per-class recall, confusion matrix, confidence threshold", "scikit-learn", "84.77% test accuracy"],
            ["Conversion check", "INT8 model re-evaluated on the same test set", "TFLite Interpreter", "83.53% test accuracy"],
        ],
        widths=[1, 2.4, 1, 1.1],
        caption="Testing carried out in this period",
    )
    d.h3("5.11.2 Unit Tests")
    d.table(
        ["#", "Test", "Checks that", "Result"],
        [
            ["1\u201312", "test_folder_to_label (12 cases)", "\u201c10\u201d, \u201c100\u201d, \u201cRs_200\u201d, \u201c500_new\u201d, \u201cTwenty\u201d, "
             "\u201ctwo_hundred\u201d, \u201cfifty rupees\u201d, \u201cBackground\u201d and \u201cinvalid\u201d map correctly; \u201c2000\u201d, \u201c1\u201d "
             "and \u201ctrain\u201d are skipped", "Pass"],
            ["13", "test_find_images_labels_and_skips", "Images are labelled from folders; the 2000 folder and non-image files are ignored", "Pass"],
            ["14", "test_split_is_stratified_disjoint_and_repeatable", "No image is in two splits; all images are used; 15% per class in test; same seed gives same split", "Pass"],
            ["15", "test_remove_duplicates", "Byte-identical files are reduced to one copy", "Pass"],
            ["16", "test_decide", "Confident \u20b9100 is spoken; 60% confidence gives the fallback; background gives the no-note message; wrong input length raises an error", "Pass"],
        ],
        widths=[0.5, 1.8, 2.6, 0.5],
        caption="Unit tests and results",
    )
    d.p(
        "The tests run in under one second. They are run before every change to the code is merged, so a change "
        "that breaks labelling or splitting is caught before it can affect a training run."
    )


def defect_section(d):
    d.h2("5.12 Defect Log")
    d.p(
        "Defects are recorded with an ID, module, severity, root cause, action taken and status, so regressions can "
        "be tracked across iterations. The table lists the defects that were measured, found or resolved during "
        "this period."
    )
    d.table(
        ["ID", "Module", "Severity", "Root cause", "Action taken", "Status"],
        [
            ["D-001", "Training", "High", "\u20b9200 and \u20b9500 could be confused (similar colour tones)",
             "Measured: \u20b9200 recall 92.9%, \u20b9500 recall 86.0%", "Monitoring"],
            ["D-002", "Conversion", "Medium", "FP32 model too large and slow for a phone", "INT8 model produced: 2.74 MB", "Resolved"],
            ["D-006", "Training", "High", "Baseline under-trained: both stages hit the epoch limit", "Cause identified from early-stopping log", "Open"],
            ["D-007", "Training", "High", "\u20b950 recall only 67.9%", "Recorded in per-class evaluation", "Open"],
            ["D-008", "Conversion", "Medium", "INT8 accuracy drop 1.24 points (> 1)", "Measured on the full test set", "Open"],
            ["D-009", "Design", "Medium", "Spoken result must play on the glasses, not the phone",
             "Prompts stored as WAV files in LittleFS on the ESP32 and played through I2S", "Resolved"],
            ["D-010", "Data", "High", "Old-series \u20b910/20/50/100 notes missing from synopsis plan", "Added to data protocol under the same labels", "Resolved"],
            ["D-011", "Hardware", "Medium", "Notes too dark to recognise in low light",
             "White LED switched by a 2N7000 MOSFET on GPIO47 added to the design", "Resolved"],
        ],
        widths=[0.6, 0.9, 0.85, 1.5, 1.75, 0.95],
        caption="Defect log",
    )
    d.p(
        "D-009 was a design gap found while reviewing the synopsis. Android\u2019s TextToSpeech engine plays audio on "
        "the phone, but the user must hear the result from the glasses. The hardware design solves this by storing "
        "one pre-recorded WAV prompt per result in the ESP32-S3\u2019s flash memory (LittleFS) and playing the "
        "matching file through the MAX98357A amplifier when a result arrives. No audio has to be streamed over Wi-Fi."
    )


def hardware_section(d):
    d.h2("5.13 Wearable Hardware")
    d.p(
        "During this period the hardware of the glasses was designed in detail. All components were selected, "
        "their purpose and working were documented, the ESP32-S3 pin connections were fixed, the operating "
        "sequence of the firmware was defined and the audio prompts were specified. Safety rules for the battery "
        "and power circuit were also written down."
    )
    d.h3("5.13.1 Components")
    d.table(
        ["Component", "Purpose", "Working"],
        [
            ["ESP32-S3-N16R8 development board", "Main controller (16 MB flash, 8 MB PSRAM)",
             "Reads the button, switches the LED, starts the camera, connects to Wi-Fi, sends the JPEG, reads the JSON reply and plays the WAV prompt over I2S"],
            ["OV2640 camera module", "Captures the image of the note",
             "Connected through the board\u2019s camera connector. Captures a JPEG frame after the LED is switched on. VGA (640 \u00d7 480) is used as the starting resolution"],
            ["MAX98357A I2S amplifier", "Drives the speaker",
             "Class-D amplifier. Converts the digital I2S stream (BCLK, LRC, DIN) into an amplified speaker signal"],
            ["8-ohm speaker", "Audible feedback", "Connected across SPK+ and SPK\u2212 of the amplifier (bridge-tied output)"],
            ["Push button", "Starts a recognition cycle",
             "Normally-open button between GPIO21 and GND, INPUT_PULLUP, active LOW, 30\u201350 ms software debounce"],
            ["White LED, 100-ohm resistor, 2N7000 MOSFET", "Lights the note in poor light",
             "GPIO47 drives the MOSFET gate as a low-side switch. Resistor checked with R = (Vsupply \u2212 Vf) / Iled; gate pull-down keeps the LED off at start-up"],
            ["3.7 V 1000 mAh Li-ion battery (with BMS)", "Portable power", "Single protected cell; sized for camera, Wi-Fi, LED and audio peaks"],
            ["TP4056 charging module (USB-C)", "Charges the battery", "Constant-current / constant-voltage charging of a single Li-ion cell from 5 V USB"],
            ["5 V boost converter", "Regulated 5 V rail", "Raises the varying battery voltage to 5.0 V for the MAX98357A breakout"],
            ["LittleFS flash filesystem", "Stores the audio prompts", "WAV files uploaded to a data partition of the ESP32-S3 flash; replaces an SD card"],
        ],
        widths=[1.35, 1.2, 2.6],
        caption="Wearable hardware components",
    )
    d.photos(
        [
            ("image1.jpeg", "ESP32-S3-N16R8 board"),
            ("image2.jpeg", "OV2640 camera"),
            ("image3.jpeg", "MAX98357A I2S amplifier"),
            ("image4.jpeg", "Push button"),
            ("image5.jpeg", "2N7000 MOSFET"),
            ("image6.jpeg", "100-ohm resistor"),
            ("image7.jpeg", "3.7 V 1000 mAh Li-ion cell"),
            ("image8.jpeg", "TP4056 charger (USB-C)"),
            ("image9.jpeg", "5 V boost converter"),
        ],
        "Hardware components selected for the glasses",
    )
    d.figure("hardware", "Block diagram of the wearable hardware", 2.9)
    d.h3("5.13.2 Pin Connections")
    d.table(
        ["Device / signal", "ESP32-S3 connection", "Notes"],
        [
            ["OV2640 camera", "Onboard camera interface", "Board-specific camera pin definitions in firmware"],
            ["Push button", "GPIO21 to GND", "INPUT_PULLUP; active LOW"],
            ["LED MOSFET gate", "GPIO47", "Gate pull-down and correctly rated LED resistor"],
            ["MAX98357A BCLK", "GPIO1", "I2S bit clock"],
            ["MAX98357A LRC / WS", "GPIO2", "I2S word-select (left-right clock)"],
            ["MAX98357A DIN", "GPIO14", "I2S data from ESP32 to amplifier"],
            ["MAX98357A VIN", "Regulated 5 V", "From the boost converter"],
            ["MAX98357A GND", "Common GND", "Ground shared with controller and supply"],
            ["Speaker", "Amplifier SPK+ / SPK\u2212", "Never connected to ground"],
        ],
        widths=[1.3, 1.4, 2],
        caption="ESP32-S3 pin connections",
    )
    d.h3("5.13.3 Hardware Working Sequence")
    d.numbered(
        [
            "**Power on:** the battery and boost converter supply the ESP32-S3 and the amplifier.",
            "**Ready state:** the ESP32-S3 starts LittleFS, I2S, the camera and Wi-Fi.",
            "**Button press:** GPIO21 goes LOW; after debounce a recognition cycle starts.",
            "**Illumination and capture:** GPIO47 switches on the LED and the OV2640 captures a JPEG frame.",
            "**Image transmission:** the ESP32-S3 sends the JPEG bytes over Wi-Fi in an HTTP POST request.",
            "**Inference:** the receiving side (a Flask server in the current prototype) pre-processes the image and runs the trained model.",
            "**Response:** a JSON reply with the note and confidence fields is returned.",
            "**Voice feedback:** if the confidence meets the threshold and a valid note is returned, the matching WAV file is played through I2S and the speaker.",
            "**Error handling:** no note, low confidence, Wi-Fi, HTTP or server errors each trigger a spoken prompt.",
        ]
    )
    d.p(
        "The prototype uses a Flask server for inference so that the glasses can be tested with the trained model "
        "before the Android application exists. The JSON interface (note, confidence) is the same one the phone "
        "will provide, so the firmware does not depend on where the model runs."
    )
    d.h3("5.13.4 Audio Prompts in LittleFS")
    d.table(
        ["File", "Spoken message"],
        [
            ["10.wav", "This is a ten rupee note."],
            ["20.wav", "This is a twenty rupee note."],
            ["50.wav", "This is a fifty rupee note."],
            ["100.wav", "This is a hundred rupee note."],
            ["200.wav", "This is a two hundred rupee note."],
            ["500.wav", "This is a five hundred rupee note."],
            ["no_note.wav", "No note found, please hold a note in front of the glasses."],
            ["try_again.wav", "Please hold the note properly and try again."],
        ],
        widths=[1, 3],
        caption="Audio prompts stored on the glasses",
    )
    d.h3("5.13.5 Power and Safety Rules")
    d.bullets(
        [
            "Polarity and voltage are checked with a multimeter before the ESP32-S3 or amplifier is connected.",
            "The battery is never connected directly to a 5 V input or to a GPIO pin.",
            "A protected single-cell Li-ion battery and a TP4056 module with protection are used; the charge current is set for the cell.",
            "A basic TP4056 is not a power-path controller, so the device is not assumed to run safely while charging.",
            "The boost converter is checked for voltage dips and heating under Wi-Fi, camera, LED and audio load.",
            "The MAX98357A outputs are bridge-tied: the speaker is connected only across SPK+ and SPK\u2212.",
            "The 2N7000 pinout is taken from its datasheet, and the LED resistor is calculated from supply voltage, LED forward voltage and current.",
            "The camera ribbon and battery wiring are fixed mechanically, and exposed conductors are insulated.",
        ]
    )


# ---------------------------------------------------------------- 6
def chapter_6_technologies(d):
    d.h1("6 Technologies to be used")
    d.table(
        ["Category", "Technology", "Role"],
        [
            ["Front-end (UI)", "Android (Kotlin), Jetpack, Material Components", "Accessible single-screen app"],
            ["Back-end (ML training)", "Python, TensorFlow / Keras", "Transfer learning, training, evaluation"],
            ["Back-end (ML deployment)", "TensorFlow Lite + INT8", "Compact on-device model"],
            ["Back-end (Vision)", "tf.data, Keras preprocessing layers", "Loading, resizing, augmentation"],
            ["Back-end (Data)", "kagglehub, hashlib, scikit-learn, Matplotlib", "Download, deduplication, metrics, plots"],
            ["Back-end (Inference server)", "Flask (Python)", "Receives JPEG from the glasses and returns note and confidence as JSON"],
            ["Back-end (Voice)", "Picovoice Porcupine, WAV prompts in LittleFS", "Wake word and spoken output"],
            ["Firmware", "Arduino core for ESP32, esp32-camera, I2S, LittleFS", "Capture, HTTP POST, audio playback"],
            ["Hardware", "ESP32-S3-N16R8, OV2640, MAX98357A, TP4056, boost converter", "Wearable capture and audio"],
            ["Tools", "Google Colab, Git + GitHub, pytest, ruff", "Training, version control, testing, linting"],
        ],
        widths=[1.3, 1.8, 1.9],
        caption="Technologies used in the project",
    )
    d.h2("6.1 Software Platform")
    d.h3("a) Front-end")
    d.p(
        "The front-end is a native Android application written in Kotlin. It has a single accessible screen with a "
        "connection-status label, a large high-contrast trigger button and a settings panel for language, speech "
        "rate and volume. Every control carries a content description for TalkBack, and every state change is "
        "confirmed by speech and vibration, so the app can be operated without sight."
    )
    d.h3("b) Back-end")
    d.p(
        "Model training runs in Python with TensorFlow/Keras on Google Colab; TensorFlow 2.22.0 was used for the "
        "baseline. The trained MobileNetV2 model is converted to TensorFlow Lite with INT8 quantisation. In the "
        "hardware prototype, a Flask server runs the model and answers the glasses with a JSON reply. The ESP32-S3 "
        "firmware (Arduino C++) captures the JPEG, sends it over Wi-Fi and plays the matching WAV prompt from LittleFS."
    )
    d.p(
        "Data-handling code (labels, dataset loading, splitting, decision logic) is written as plain Python "
        "modules with no TensorFlow dependency, so it can be unit-tested on any computer in under a second."
    )
    d.h2("6.2 Hardware Platform")
    d.table(
        ["Item", "Specification"],
        [
            ["Development PC/laptop", "8 GB RAM or more (16 GB recommended for Android Studio), 256 GB SSD"],
            ["Operating system", "Windows 10/11 or Ubuntu 22.04"],
            ["Editors", "Android Studio, VS Code, Arduino IDE 2.x, Jupyter / Google Colab"],
            ["Browser", "Google Chrome (Colab, Kaggle, GitHub)"],
            ["GPU for training", "Google Colab NVIDIA T4"],
            ["Target phone", "Mid-range Android phone, Android 10 or later, 4 GB RAM or more"],
            ["Wearable", "ESP32-S3-N16R8 + OV2640, MAX98357A + 8-ohm speaker, push button, white LED + 2N7000, 3.7 V 1000 mAh Li-ion + TP4056, 5 V boost converter"],
        ],
        widths=[1.2, 3],
        caption="Hardware platform",
    )
    d.h2("6.3 Tools")
    d.table(
        ["Tool", "Vendor", "Version", "Purpose / phase"],
        [
            ["TensorFlow / Keras", "Google (open source)", "2.22.0", "Model training, transfer learning"],
            ["TensorFlow Lite", "Google (open source)", "2.22.0", "Conversion, INT8 quantisation"],
            ["Python", "Python Software Foundation", "3.11", "Data pipeline, scripts"],
            ["Google Colab", "Google", "Web", "GPU training"],
            ["kagglehub", "Kaggle (Google)", "Latest", "Dataset download"],
            ["scikit-learn", "Open source", "Colab default", "Metrics, confusion matrix"],
            ["Matplotlib", "Open source", "Colab default", "Plots"],
            ["Flask", "Pallets (open source)", "3.x", "Inference server for the hardware prototype"],
            ["pytest", "Open source", "9.x", "Unit testing"],
            ["ruff", "Astral (open source)", "Latest", "Code style checking"],
            ["Git + GitHub", "GitHub Inc.", "github.com", "Version control, pull requests"],
            ["Arduino IDE", "Arduino (open source)", "2.x", "ESP32-S3 firmware"],
            ["Android Studio", "Google / JetBrains", "2024.x or later", "Android app"],
            ["Kotlin", "JetBrains", "2.x", "App language"],
            ["Picovoice Porcupine", "Picovoice Inc.", "3.x", "Offline wake word"],
            ["Tinkercad / Fusion 360", "Autodesk", "Web / 2024", "3D frame model"],
            ["draw.io", "JGraph (open source)", "Web", "Diagrams"],
        ],
        widths=[1.4, 1.5, 1.1, 2],
        caption="Tools, vendors, versions and purpose",
    )
    d.p(
        "One change from the synopsis: the synopsis listed GitLab for version control and defect tracking. The team "
        "uses GitHub instead, with the same workflow (repository, issues, pull requests)."
    )


# ---------------------------------------------------------------- 7
def chapter_7_advantages(d):
    d.h1("7 Advantages of this Project")
    d.bullets(
        [
            "**Discreet and non-stigmatising.** The device looks like ordinary eyeglasses.",
            "**Hands-free.** A button press or spoken phrase starts recognition; there is no phone to aim.",
            "**Offline and private.** Recognition runs on the phone. No images or audio leave the device. The baseline "
            "has already shown that the model fits in 2.74 MB.",
            "**Safe by design.** The confidence threshold was chosen from data so that wrong spoken answers stay rare; "
            "the system asks for a retry instead of guessing.",
            "**Trained on Indian notes.** The model is trained on INR notes, including both old and new series designs.",
            "**Affordable.** The glasses use low-cost parts (about \u20b93,000 in total according to the synopsis estimate), "
            "and the app runs on a mid-range Android phone.",
            "**Reproducible and extensible.** The pipeline (dataset \u2192 MobileNetV2 \u2192 TFLite \u2192 Android) is automated "
            "and tested, so it can be retrained for other currencies or objects.",
        ]
    )
    d.p(
        "The primary beneficiaries are visually impaired people in India, including blind students, elderly users "
        "with low vision, and daily-wage earners and vendors who handle cash regularly. Secondary beneficiaries are "
        "NGOs and blind schools that could provide the device at low cost."
    )
    d.h2("7.1 Learning Outcomes for the Team")
    d.p("This period also built skills the team needs for the rest of the project:")
    d.bullets(
        [
            "Representing images as arrays and building a tf.data input pipeline.",
            "Transfer learning and fine-tuning of a pre-trained CNN.",
            "Recognising overfitting and under-training from training curves and early-stopping behaviour.",
            "Evaluating a classifier with accuracy, precision, recall, F1 and a confusion matrix.",
            "Avoiding data leakage through duplicate removal and correct splitting.",
            "Post-training quantisation for mobile deployment.",
            "Version control with Git and pull requests, and automated unit testing.",
        ]
    )


# ---------------------------------------------------------------- 8
def chapter_8_future(d):
    d.h1("8 Future Scope and further enhancement of the Project")
    d.bullets(
        [
            "Move from classification to object detection (for example YOLOv8n) to recognise several notes in one frame "
            "and announce a total (\u201cyou have 650 rupees\u201d).",
            "Coin recognition (\u20b91, \u20b92, \u20b95, \u20b910, \u20b920).",
            "Counterfeit detection using UV and security-feature analysis.",
            "Multi-currency support (USD, EUR) with a spoken \u201cswitch currency\u201d command.",
            "An on-device or cloud conversational assistant for richer questions.",
            "More assistive functions on the same hardware: text reading (OCR), object recognition and obstacle alerts.",
            "A custom PCB with a smaller camera module, a Bluetooth-earpiece mode and an iOS version.",
            "A companion app that lets a sighted family member help remotely.",
        ]
    )


# ---------------------------------------------------------------- 9
def chapter_9_team(d):
    d.h1("9 Team Details")
    d.table(
        ["Project Name & ID", "Course Name", "Student ID", "Student Name", "Role", "Signature"],
        [
            ["Vision-Assist", "B.Tech (CSE)", "2312140100057", "Saurabh Shukla", "Developer", ""],
            ["", "", "2312140100030", "Madhukar Shukla", "Developer", ""],
            ["", "", "2312140100001", "Abhijeet Singh", "Designer", ""],
            ["", "", "2312140100025", "Dhananjay Chaudhary", "Tester", ""],
        ],
        widths=[1.3, 1, 1.2, 1.3, 0.9, 1],
        caption="Team details",
    )


# ---------------------------------------------------------------- 10
def chapter_10_conclusion(d):
    d.h1("10 Conclusion")
    d.p(
        "In the first reporting period the team completed requirement analysis, set up the project repository, "
        "wrote a data collection protocol and built a complete, tested machine-learning pipeline. The pipeline "
        "takes raw banknote images, cleans and splits them, trains a MobileNetV2 model with transfer learning, "
        "evaluates it and produces a 2.74 MB TensorFlow Lite INT8 model."
    )
    d.p(
        "The baseline model reaches 84.77% test accuracy on 13,467 public images, and 83.53% after INT8 "
        "conversion. The evaluation also explains the gap to the 95% target: both training stages ended at their "
        "epoch limit while validation loss was still improving, and the \u20b950 class has the lowest recall."
    )
    d.p(
        "The hardware of the glasses was designed in detail: components were selected, ESP32-S3 pin connections "
        "fixed, the firmware working sequence defined, audio prompts stored in LittleFS specified and power-safety "
        "rules written down. Storing the prompts on the glasses solved the audio-routing gap found in the synopsis, "
        "and a MOSFET-switched LED handles low light."
    )
    d.p(
        "Several design decisions made in this period strengthen the system. The confidence threshold is chosen from "
        "validation data with a limit on wrong spoken answers, so the system prefers a retry to a wrong answer. The "
        "dataset protocol includes old-series notes and splits by physical note, which avoids an inflated score. The "
        "decision logic and data code are unit-tested, and the training notebook is generated from the tested code."
    )


# ---------------------------------------------------------------- 11
def chapter_11_references(d):
    d.h1("11 References")
    d.numbered(
        [
            "Sandler, M., Howard, A., Zhu, M., Zhmoginov, A., & Chen, L.-C. (2018). MobileNetV2: Inverted Residuals and "
            "Linear Bottlenecks. Proceedings of IEEE/CVF CVPR 2018. arXiv:1801.04381.",
            "Jacob, B., et al. (2018). Quantization and Training of Neural Networks for Efficient Integer-Arithmetic-Only "
            "Inference. Proceedings of IEEE/CVF CVPR 2018. arXiv:1712.05877.",
            "TensorFlow. Transfer learning and fine-tuning. https://www.tensorflow.org/tutorials/images/transfer_learning",
            "TensorFlow Lite. Post-training integer quantization. https://www.tensorflow.org/lite/performance/post_training_quantization",
            "Google. TensorFlow Lite for Android developer guide. https://www.tensorflow.org/lite/android",
            "Google. Android TextToSpeech API reference. https://developer.android.com/reference/android/speech/tts/TextToSpeech",
            "Google. Build accessible apps (TalkBack). https://developer.android.com/guide/topics/ui/accessibility",
            "Picovoice. Porcupine Wake Word Engine documentation. https://picovoice.ai/docs/porcupine/",
            "Espressif Systems. ESP32-S3 Series Datasheet. https://www.espressif.com/en/products/socs/esp32-s3",
            "Random Nerd Tutorials. ESP32-CAM Video Streaming Web Server. https://randomnerdtutorials.com/esp32-cam-video-streaming-web-server/",
            "Reserve Bank of India. Mahatma Gandhi (New) Series banknotes. https://www.rbi.org.in/Scripts/ic_banknotes.aspx",
            "World Health Organization (2023). Blindness and vision impairment: Fact sheet. "
            "https://www.who.int/news-room/fact-sheets/detail/blindness-and-visual-impairment",
            "Goodfellow, I., Bengio, Y., & Courville, A. (2016). Deep Learning. MIT Press.",
            "omkarshinde23. Indian_Currency_Notes [dataset]. Kaggle. https://www.kaggle.com/datasets/omkarshinde23/indian-currency-notes",
            "abhaysharma01702. Indian Currency Notes Dataset [dataset]. Kaggle. https://www.kaggle.com/datasets/abhaysharma01702/indian-currency-dataset",
            "Deng, J., Dong, W., Socher, R., Li, L.-J., Li, K., & Fei-Fei, L. (2009). ImageNet: A Large-Scale Hierarchical "
            "Image Database. Proceedings of IEEE CVPR 2009.",
            "Howard, A. G., et al. (2017). MobileNets: Efficient Convolutional Neural Networks for Mobile Vision "
            "Applications. arXiv:1704.04861.",
            "Kingma, D. P., & Ba, J. (2015). Adam: A Method for Stochastic Optimization. ICLR 2015. arXiv:1412.6980.",
            "Pedregosa, F., et al. (2011). Scikit-learn: Machine Learning in Python. Journal of Machine Learning "
            "Research, 12, 2825\u20132830.",
            "Shorten, C., & Khoshgoftaar, T. M. (2019). A survey on Image Data Augmentation for Deep Learning. Journal of "
            "Big Data, 6, 60.",
            "Reserve Bank of India (2020). MANI (Mobile Aided Note Identifier) app for the visually impaired. Press "
            "release, January 2020. https://www.rbi.org.in",
            "Analog Devices (Maxim Integrated). MAX98357A/MAX98357B Tiny, Low-Cost, PCM Class D Amplifier with Class AB "
            "Performance. Datasheet.",
            "NanJing Top Power ASIC Corp. TP4056 1A Standalone Linear Li-ion Battery Charger. Datasheet.",
            "Espressif Systems. esp32-camera driver. https://github.com/espressif/esp32-camera",
            "Espressif Systems. ESP-IDF Programming Guide: I2S and LittleFS / SPIFFS. https://docs.espressif.com",
            "Pallets Projects. Flask documentation. https://flask.palletsprojects.com",
        ]
    )
