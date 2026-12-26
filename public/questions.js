const GROUPS = {
    "Programming": [
        "Python",
        "JavaScript",
        "TypeScript",
        "C",
        "C++",
        "C#",
        "Java",
        "Go",
        "Rust",
        "Swift",
        "Kotlin",
        "PHP",
        "Ruby",
        "Dart",
        "Lua",
        "R",
        "Scala",
        "Perl",
        "Bash",
        "PowerShell",
        "Assembly",
        "SQL",
        "HTML",
        "CSS",
        "Haskell",
        "Elixir",
        "Zig",
        "Solidity",
        "Julia",
        "MATLAB"
    ],
    "Operating Systems": [
        "Linux",
        "Linux Mint",
        "macOS",
        "Ubuntu",
        "Debian",
        "Kali Linux",
        "Fedora",
        "Arch Linux",
        "Parrot OS",
        "FreeBSD"
    ],
    "Cybersecurity": [
        "Cybersecurity",
        "Networking"
    ],
    "DevOps": [
        "DevOps",
        "AWS",
        "Docker",
        "Kubernetes",
        "Git",
        "GitHub",
        "Terraform"
    ]
};

const BANK = {
    "Python": {
        "icon": "Py",
        "desc": "Ծրագրավորման լեզու",
        "levels": {
            "easy": [
                {
                    "q": "print(2 + 3) ի՞նչ կտպի։",
                    "a": "5",
                    "options": [
                        "5",
                        "23",
                        "6",
                        "Error"
                    ]
                },
                {
                    "q": "Ո՞րն է ցուցակը։",
                    "a": "[1, 2]",
                    "options": [
                        "[1, 2]",
                        "(1, 2)",
                        "{1, 2}",
                        "\"12\""
                    ]
                },
                {
                    "q": "Ո՞ր բառով է սահմանվում ֆունկցիան։",
                    "a": "def",
                    "options": [
                        "def",
                        "func",
                        "function",
                        "define"
                    ]
                }
            ],
            "medium": [
                {
                    "q": "len(\"hello\") արժեքը։",
                    "a": "5",
                    "options": [
                        "5",
                        "4",
                        "6",
                        "0"
                    ]
                },
                {
                    "q": "range(3) ի՞նչ թվեր է տալիս։",
                    "a": "0, 1, 2",
                    "options": [
                        "0, 1, 2",
                        "1, 2, 3",
                        "0, 1, 2, 3",
                        "3"
                    ]
                },
                {
                    "q": "Ո՞րն է բացառություն մշակելու ձևը։",
                    "a": "try / except",
                    "options": [
                        "try / except",
                        "if / else",
                        "for / in",
                        "def / return"
                    ]
                }
            ],
            "hard": [
                {
                    "q": "Ի՞նչ է generator-ի yield-ը։",
                    "a": "Արտադրում է արժեք և պահպանում վիճակը",
                    "options": [
                        "Արտադրում է արժեք և պահպանում վիճակը",
                        "Ավարտում է ծրագիրը",
                        "Ջնջում է արժեքը",
                        "Ներմուծում է մոդուլ"
                    ]
                },
                {
                    "q": "Ի՞նչ է dict-ի միջին որոնման բարդությունը ըստ բանալու։",
                    "a": "O(1)",
                    "options": [
                        "O(1)",
                        "O(n)",
                        "O(n²)",
                        "O(log n)"
                    ]
                },
                {
                    "q": "Ի՞նչ է context manager-ի հիմնական նպատակը։",
                    "a": "Ռեսուրսների կառավարում",
                    "options": [
                        "Ռեսուրսների կառավարում",
                        "Տիպի փոխարկում",
                        "Ցիկլի արագացում",
                        "Կոդի գաղտնագրում"
                    ]
                }
            ]
        }
    },
    "JavaScript": {
        "icon": "JS",
        "desc": "Վեբ և ծրագրավորում",
        "levels": {
            "easy": [
                {
                    "q": "Ո՞ր հրամանն է տպում console-ում։",
                    "a": "console.log()",
                    "options": [
                        "console.log()",
                        "print()",
                        "echo()",
                        "write()"
                    ]
                },
                {
                    "q": "let x = 2; x++; արժեքը։",
                    "a": "3",
                    "options": [
                        "3",
                        "2",
                        "4",
                        "0"
                    ]
                },
                {
                    "q": "Ո՞րն է boolean արժեք։",
                    "a": "true",
                    "options": [
                        "true",
                        "\"true\"",
                        "123",
                        "[]"
                    ]
                }
            ],
            "medium": [
                {
                    "q": "=== ի՞նչ է ստուգում։",
                    "a": "Արժեքը և տիպը",
                    "options": [
                        "Արժեքը և տիպը",
                        "Միայն արժեքը",
                        "Միայն երկարությունը",
                        "Փոփոխականի անունը"
                    ]
                },
                {
                    "q": "DOM տարր ընտրելու մեթոդը։",
                    "a": "querySelector()",
                    "options": [
                        "querySelector()",
                        "selectFile()",
                        "getCSS()",
                        "findHTML()"
                    ]
                },
                {
                    "q": "Ո՞ր մեթոդն է լսում click-ը։",
                    "a": "addEventListener()",
                    "options": [
                        "addEventListener()",
                        "addClick()",
                        "listenCSS()",
                        "clickEvent()"
                    ]
                }
            ],
            "hard": [
                {
                    "q": "Promise-ի await-ը ի՞նչ է անում async ֆունկցիայում։",
                    "a": "Սպասում է արդյունքին՝ առանց ամբողջ thread-ը արգելափակելու",
                    "options": [
                        "Սպասում է արդյունքին՝ առանց ամբողջ thread-ը արգելափակելու",
                        "Ջնջում է Promise-ը",
                        "Անջատում է event loop-ը",
                        "Ստեղծում է CSS"
                    ]
                },
                {
                    "q": "Closure-ը ի՞նչ է պահպանում։",
                    "a": "Արտաքին lexical scope-ի հասանելիությունը",
                    "options": [
                        "Արտաքին lexical scope-ի հասանելիությունը",
                        "Միայն HTML-ը",
                        "Միայն թվերը",
                        "Բրաուզերի history-ն"
                    ]
                },
                {
                    "q": "Array.map() ի՞նչ է վերադարձնում։",
                    "a": "Նոր զանգված",
                    "options": [
                        "Նոր զանգված",
                        "Միշտ թիվ",
                        "Միայն առաջին տարրը",
                        "undefined"
                    ]
                }
            ]
        }
    },
    "TypeScript": {
        "levels": {
            "easy": [
                {
                    "q": "Which keyword declares an interface?",
                    "a": "interface",
                    "options": [
                        "interface",
                        "class",
                        "package",
                        "def"
                    ]
                }
            ],
            "medium": [
                {
                    "q": "What does unknown require before use?",
                    "a": "Type narrowing",
                    "options": [
                        "Type narrowing",
                        "Automatic casting",
                        "Compilation off",
                        "Global scope"
                    ]
                }
            ],
            "hard": [
                {
                    "q": "What does keyof T produce?",
                    "a": "Union of property keys",
                    "options": [
                        "Union of property keys",
                        "Array of values",
                        "Runtime object",
                        "Boolean"
                    ]
                }
            ]
        }
    },
    "C": {
        "icon": "C",
        "desc": "Համակարգային ծրագրավորում",
        "levels": {
            "easy": [
                {
                    "q": "Ո՞ր ֆունկցիան է տպում տեքստը։",
                    "a": "printf()",
                    "options": [
                        "printf()",
                        "print()",
                        "console.log()",
                        "echo()"
                    ]
                },
                {
                    "q": "Ո՞րն է ամբողջ թվի տիպը։",
                    "a": "int",
                    "options": [
                        "int",
                        "str",
                        "text",
                        "bool[]"
                    ]
                },
                {
                    "q": "Ո՞ր նշանն է ավարտում սովորական հրամանը։",
                    "a": ";",
                    "options": [
                        ";",
                        ":",
                        "#",
                        "@"
                    ]
                }
            ],
            "medium": [
                {
                    "q": "Ի՞նչ է pointer-ը պահում։",
                    "a": "Հասցե",
                    "options": [
                        "Հասցե",
                        "Միայն տեքստ",
                        "Ֆայլի անուն",
                        "Ցիկլ"
                    ]
                },
                {
                    "q": "malloc()-ը ի՞նչ է անում։",
                    "a": "Հիշողություն է հատկացնում",
                    "options": [
                        "Հիշողություն է հատկացնում",
                        "Տպում է տեքստ",
                        "Փակում է ծրագիրը",
                        "Ստեղծում է thread"
                    ]
                },
                {
                    "q": "Ո՞ր օպերատորն է ստանում փոփոխականի հասցեն։",
                    "a": "&",
                    "options": [
                        "&",
                        "%",
                        "+",
                        "!"
                    ]
                }
            ],
            "hard": [
                {
                    "q": "free()-ից հետո pointer-ը օգտագործելը ի՞նչ վտանգ ունի։",
                    "a": "Use-after-free",
                    "options": [
                        "Use-after-free",
                        "DNS error",
                        "Syntax highlighting",
                        "Dead code only"
                    ]
                },
                {
                    "q": "Ինչ է undefined behavior-ը։",
                    "a": "Ստանդարտով չսահմանված վարք",
                    "options": [
                        "Ստանդարտով չսահմանված վարք",
                        "Միշտ նույն սխալը",
                        "Միշտ զրո",
                        "Պարտադիր compile error"
                    ]
                },
                {
                    "q": "sizeof(char) արժեքը C-ում։",
                    "a": "1",
                    "options": [
                        "1",
                        "2",
                        "4",
                        "8"
                    ]
                }
            ]
        }
    },
    "C++": {
        "icon": "C++",
        "desc": "Օբյեկտային ծրագրավորում",
        "levels": {
            "easy": [
                {
                    "q": "Ո՞րն է ելքի հոսքը։",
                    "a": "std::cout",
                    "options": [
                        "std::cout",
                        "std::cin",
                        "printf միայն",
                        "input()"
                    ]
                },
                {
                    "q": "Ո՞ր բառով է հայտարարվում դասը։",
                    "a": "class",
                    "options": [
                        "class",
                        "def",
                        "module",
                        "package"
                    ]
                },
                {
                    "q": "Ո՞րն է մեկնաբանություն։",
                    "a": "// comment",
                    "options": [
                        "// comment",
                        "** comment",
                        "@@ comment",
                        "!! comment"
                    ]
                }
            ],
            "medium": [
                {
                    "q": "std::vector-ը ի՞նչ է։",
                    "a": "Դինամիկ զանգված",
                    "options": [
                        "Դինամիկ զանգված",
                        "Ֆայլ",
                        "Socket",
                        "Thread"
                    ]
                },
                {
                    "q": "Constructor-ը ե՞րբ է կանչվում։",
                    "a": "Օբյեկտ ստեղծելիս",
                    "options": [
                        "Օբյեկտ ստեղծելիս",
                        "Միայն ջնջելիս",
                        "Միայն compile-ից առաջ",
                        "Երբեք"
                    ]
                },
                {
                    "q": "Ո՞րն է reference-ի նշանը հայտարարության մեջ։",
                    "a": "&",
                    "options": [
                        "&",
                        "%",
                        "#",
                        "@"
                    ]
                }
            ],
            "hard": [
                {
                    "q": "RAII-ի նպատակը։",
                    "a": "Ռեսուրսը կապել օբյեկտի կյանքի տևողությանը",
                    "options": [
                        "Ռեսուրսը կապել օբյեկտի կյանքի տևողությանը",
                        "Ջնջել բոլոր class-երը",
                        "Արագացնել DNS-ը",
                        "Փոխել compiler-ը"
                    ]
                },
                {
                    "q": "std::unique_ptr-ի հատկությունը։",
                    "a": "Միանձնյա ownership",
                    "options": [
                        "Միանձնյա ownership",
                        "Անսահման պատճենում",
                        "Միայն integer",
                        "Չի ազատում հիշողությունը"
                    ]
                },
                {
                    "q": "virtual destructor-ը ինչո՞ւ է պետք polymorphic base-ում։",
                    "a": "Ճիշտ ոչնչացման համար base pointer-ով",
                    "options": [
                        "Ճիշտ ոչնչացման համար base pointer-ով",
                        "Արագ տպելու",
                        "Նոր namespace-ի",
                        "Սինտաքսի գույնի"
                    ]
                }
            ]
        }
    },
    "C#": {
        "levels": {
            "easy": [
                {
                    "q": "Which keyword declares a class?",
                    "a": "class",
                    "options": [
                        "class",
                        "def",
                        "structural",
                        "package"
                    ]
                }
            ],
            "medium": [
                {
                    "q": "Which type represents a sequence of characters?",
                    "a": "string",
                    "options": [
                        "string",
                        "int",
                        "bool",
                        "double"
                    ]
                }
            ],
            "hard": [
                {
                    "q": "What does IDisposable support?",
                    "a": "Deterministic resource cleanup",
                    "options": [
                        "Deterministic resource cleanup",
                        "Garbage collector removal",
                        "Inheritance prevention",
                        "Thread creation"
                    ]
                }
            ]
        }
    },
    "Java": {
        "levels": {
            "easy": [
                {
                    "q": "Which keyword creates an object?",
                    "a": "new",
                    "options": [
                        "new",
                        "def",
                        "make",
                        "alloc"
                    ]
                }
            ],
            "medium": [
                {
                    "q": "Which collection stores key-value pairs?",
                    "a": "Map",
                    "options": [
                        "Map",
                        "List",
                        "Set",
                        "Queue"
                    ]
                }
            ],
            "hard": [
                {
                    "q": "What does volatile guarantee for a field?",
                    "a": "Visibility across threads",
                    "options": [
                        "Visibility across threads",
                        "Atomic increments",
                        "No garbage collection",
                        "Immutable objects"
                    ]
                }
            ]
        }
    },
    "Go": {
        "icon": "Go",
        "desc": "Backend և համակարգեր",
        "levels": {
            "easy": [
                {
                    "q": "Ո՞ր բառով է ֆունկցիան։",
                    "a": "func",
                    "options": [
                        "func",
                        "def",
                        "function",
                        "fn"
                    ]
                },
                {
                    "q": "Ո՞րն է հիմնական package-ը executable-ի համար։",
                    "a": "main",
                    "options": [
                        "main",
                        "start",
                        "app",
                        "root"
                    ]
                },
                {
                    "q": "Ո՞րն է կարճ փոփոխականի հայտարարումը։",
                    "a": "x := 1",
                    "options": [
                        "x := 1",
                        "x => 1",
                        "let x = 1",
                        "var: x"
                    ]
                }
            ],
            "medium": [
                {
                    "q": "goroutine սկսելու բառը։",
                    "a": "go",
                    "options": [
                        "go",
                        "thread",
                        "async",
                        "run"
                    ]
                },
                {
                    "q": "Ի՞նչ է channel-ը։",
                    "a": "Տվյալների հաղորդակցման միջոց",
                    "options": [
                        "Տվյալների հաղորդակցման միջոց",
                        "CSS selector",
                        "Ֆայլի տեսակ",
                        "Compiler flag"
                    ]
                },
                {
                    "q": "Ո՞րն է deferred կանչի բառը։",
                    "a": "defer",
                    "options": [
                        "defer",
                        "later",
                        "await",
                        "finally"
                    ]
                }
            ],
            "hard": [
                {
                    "q": "select-ը channel-ների հետ ի՞նչ է անում։",
                    "a": "Ընտրում է պատրաստ հաղորդակցությունը",
                    "options": [
                        "Ընտրում է պատրաստ հաղորդակցությունը",
                        "Ջնջում է goroutine-ները",
                        "Ստեղծում է database",
                        "Փոխում է տիպը"
                    ]
                },
                {
                    "q": "context cancellation-ը ինչի՞ համար է։",
                    "a": "Աշխատանքի դադարեցման ազդանշան",
                    "options": [
                        "Աշխատանքի դադարեցման ազդանշան",
                        "Կոդի compile",
                        "Տեքստի ձևավորում",
                        "Հիշողության հասցե"
                    ]
                },
                {
                    "q": "Mutex-ի նպատակը։",
                    "a": "Համատեղ վիճակի պաշտպանություն",
                    "options": [
                        "Համատեղ վիճակի պաշտպանություն",
                        "DNS lookup",
                        "JSON parsing",
                        "HTTP redirect"
                    ]
                }
            ]
        }
    },
    "Rust": {
        "icon": "Rs",
        "desc": "Հիշողության անվտանգություն",
        "levels": {
            "easy": [
                {
                    "q": "Ֆունկցիայի բանալի բառը։",
                    "a": "fn",
                    "options": [
                        "fn",
                        "def",
                        "func",
                        "function"
                    ]
                },
                {
                    "q": "Փոփոխական հայտարարելու բառը։",
                    "a": "let",
                    "options": [
                        "let",
                        "int",
                        "make",
                        "declare"
                    ]
                },
                {
                    "q": "Ո՞ր մակրոն է տպում տող։",
                    "a": "println!",
                    "options": [
                        "println!",
                        "print()",
                        "echo()",
                        "log()"
                    ]
                }
            ],
            "medium": [
                {
                    "q": "mut-ը ի՞նչ է նշանակում։",
                    "a": "Փոփոխելի",
                    "options": [
                        "Փոփոխելի",
                        "Մասնավոր",
                        "Անփոփոխ",
                        "Ասինխրոն"
                    ]
                },
                {
                    "q": "Option-ի տարբերակները։",
                    "a": "Some և None",
                    "options": [
                        "Some և None",
                        "Ok և Err",
                        "True և False",
                        "Start և End"
                    ]
                },
                {
                    "q": "Borrowing-ի նշանը։",
                    "a": "&",
                    "options": [
                        "&",
                        "#",
                        "@",
                        "%"
                    ]
                }
            ],
            "hard": [
                {
                    "q": "Ownership-ը ինչի՞ն է նպաստում։",
                    "a": "Հիշողության անվտանգ կառավարմանը",
                    "options": [
                        "Հիշողության անվտանգ կառավարմանը",
                        "CSS գույներին",
                        "DNS resolution-ին",
                        "SQL JOIN-ին"
                    ]
                },
                {
                    "q": "Result-ի տարբերակները։",
                    "a": "Ok և Err",
                    "options": [
                        "Ok և Err",
                        "Some և None",
                        "True և False",
                        "One և Two"
                    ]
                },
                {
                    "q": "Lifetime-ը ինչի՞ն է վերաբերում։",
                    "a": "Հղումների վավերության տևողությանը",
                    "options": [
                        "Հղումների վավերության տևողությանը",
                        "CPU հաճախականությանը",
                        "Ֆայլի չափին",
                        "Ցանցի պորտին"
                    ]
                }
            ]
        }
    },
    "Swift": {
        "levels": {
            "easy": [
                {
                    "q": "Which keyword declares a constant?",
                    "a": "let",
                    "options": [
                        "let",
                        "var",
                        "def",
                        "mut"
                    ]
                }
            ],
            "medium": [
                {
                    "q": "What does an optional represent?",
                    "a": "A value or nil",
                    "options": [
                        "A value or nil",
                        "Only integers",
                        "A thread",
                        "A loop"
                    ]
                }
            ],
            "hard": [
                {
                    "q": "What does ARC manage?",
                    "a": "Object reference counts",
                    "options": [
                        "Object reference counts",
                        "CPU registers",
                        "SQL queries",
                        "Network routes"
                    ]
                }
            ]
        }
    },
    "Kotlin": {
        "levels": {
            "easy": [
                {
                    "q": "Which keyword declares a read-only variable?",
                    "a": "val",
                    "options": [
                        "val",
                        "var",
                        "let",
                        "def"
                    ]
                }
            ],
            "medium": [
                {
                    "q": "Which operator safely accesses a nullable value?",
                    "a": "?.",
                    "options": [
                        "?.",
                        "!!",
                        "++",
                        "::"
                    ]
                }
            ],
            "hard": [
                {
                    "q": "What is a suspend function used for?",
                    "a": "Coroutine suspension",
                    "options": [
                        "Coroutine suspension",
                        "Blocking every thread",
                        "Deleting objects",
                        "Static linking"
                    ]
                }
            ]
        }
    },
    "PHP": {
        "levels": {
            "easy": [
                {
                    "q": "What prefix starts a variable?",
                    "a": "$",
                    "options": [
                        "$",
                        "@",
                        "#",
                        "%"
                    ]
                }
            ],
            "medium": [
                {
                    "q": "Which operator concatenates strings?",
                    "a": ".",
                    "options": [
                        ".",
                        "+",
                        "&",
                        "*"
                    ]
                }
            ],
            "hard": [
                {
                    "q": "What helps prevent SQL injection?",
                    "a": "Prepared statements",
                    "options": [
                        "Prepared statements",
                        "String concatenation",
                        "HTML comments",
                        "Base64"
                    ]
                }
            ]
        }
    },
    "Ruby": {
        "levels": {
            "easy": [
                {
                    "q": "Which keyword defines a method?",
                    "a": "def",
                    "options": [
                        "def",
                        "func",
                        "fn",
                        "void"
                    ]
                }
            ],
            "medium": [
                {
                    "q": "Which method transforms an array?",
                    "a": "map",
                    "options": [
                        "map",
                        "puts",
                        "exit",
                        "require"
                    ]
                }
            ],
            "hard": [
                {
                    "q": "What is a closure-like callable object?",
                    "a": "Proc",
                    "options": [
                        "Proc",
                        "Integer",
                        "Symbol",
                        "File"
                    ]
                }
            ]
        }
    },
    "Dart": {
        "levels": {
            "easy": [
                {
                    "q": "Which keyword declares a compile-time constant?",
                    "a": "const",
                    "options": [
                        "const",
                        "var",
                        "let",
                        "def"
                    ]
                }
            ],
            "medium": [
                {
                    "q": "What type represents an asynchronous result?",
                    "a": "Future",
                    "options": [
                        "Future",
                        "String",
                        "Map",
                        "Set"
                    ]
                }
            ],
            "hard": [
                {
                    "q": "What does a Stream represent?",
                    "a": "Asynchronous events",
                    "options": [
                        "Asynchronous events",
                        "Single constant",
                        "CPU register",
                        "Static file"
                    ]
                }
            ]
        }
    },
    "Lua": {
        "levels": {
            "easy": [
                {
                    "q": "Which keyword declares a local variable?",
                    "a": "local",
                    "options": [
                        "local",
                        "let",
                        "def",
                        "var"
                    ]
                }
            ],
            "medium": [
                {
                    "q": "What is Lua's main associative structure?",
                    "a": "table",
                    "options": [
                        "table",
                        "class",
                        "tuple",
                        "struct"
                    ]
                }
            ],
            "hard": [
                {
                    "q": "What can customize table operations?",
                    "a": "Metatable",
                    "options": [
                        "Metatable",
                        "Package name",
                        "Comment",
                        "Loop index"
                    ]
                }
            ]
        }
    },
    "R": {
        "levels": {
            "easy": [
                {
                    "q": "Which function combines values into a vector?",
                    "a": "c()",
                    "options": [
                        "c()",
                        "print()",
                        "sum()",
                        "quit()"
                    ]
                }
            ],
            "medium": [
                {
                    "q": "Which function computes an arithmetic mean?",
                    "a": "mean()",
                    "options": [
                        "mean()",
                        "median()",
                        "sort()",
                        "length()"
                    ]
                }
            ],
            "hard": [
                {
                    "q": "What does vectorization avoid?",
                    "a": "Explicit elementwise loops",
                    "options": [
                        "Explicit elementwise loops",
                        "All memory",
                        "All functions",
                        "All arithmetic"
                    ]
                }
            ]
        }
    },
    "Scala": {
        "levels": {
            "easy": [
                {
                    "q": "Which keyword declares an immutable binding?",
                    "a": "val",
                    "options": [
                        "val",
                        "var",
                        "def",
                        "let"
                    ]
                }
            ],
            "medium": [
                {
                    "q": "What represents an optional value?",
                    "a": "Option",
                    "options": [
                        "Option",
                        "Unit",
                        "Int",
                        "Nothing"
                    ]
                }
            ],
            "hard": [
                {
                    "q": "What does a sealed trait restrict?",
                    "a": "Direct subclasses to the same source file",
                    "options": [
                        "Direct subclasses to the same source file",
                        "All instances",
                        "All functions",
                        "All imports"
                    ]
                }
            ]
        }
    },
    "Perl": {
        "levels": {
            "easy": [
                {
                    "q": "Which prefix marks a scalar?",
                    "a": "$",
                    "options": [
                        "$",
                        "@",
                        "%",
                        "&"
                    ]
                }
            ],
            "medium": [
                {
                    "q": "Which prefix marks an array?",
                    "a": "@",
                    "options": [
                        "@",
                        "$",
                        "#",
                        "%"
                    ]
                }
            ],
            "hard": [
                {
                    "q": "What does strict encourage?",
                    "a": "Explicit declarations",
                    "options": [
                        "Explicit declarations",
                        "Implicit globals",
                        "No variables",
                        "No functions"
                    ]
                }
            ]
        }
    },
    "Bash": {
        "levels": {
            "easy": [
                {
                    "q": "Which command prints text?",
                    "a": "echo",
                    "options": [
                        "echo",
                        "cd",
                        "ls",
                        "pwd"
                    ]
                }
            ],
            "medium": [
                {
                    "q": "What does $1 refer to?",
                    "a": "First positional argument",
                    "options": [
                        "First positional argument",
                        "Exit status",
                        "Process ID",
                        "Home folder"
                    ]
                }
            ],
            "hard": [
                {
                    "q": "Why use quotes around \"$var\"?",
                    "a": "Avoid word splitting and glob expansion",
                    "options": [
                        "Avoid word splitting and glob expansion",
                        "Run as root",
                        "Encrypt text",
                        "Create a file"
                    ]
                }
            ]
        }
    },
    "PowerShell": {
        "levels": {
            "easy": [
                {
                    "q": "Which command lists directory items?",
                    "a": "Get-ChildItem",
                    "options": [
                        "Get-ChildItem",
                        "Get-Date",
                        "Write-Host",
                        "Get-Help"
                    ]
                }
            ],
            "medium": [
                {
                    "q": "What flows through its pipeline?",
                    "a": "Objects",
                    "options": [
                        "Objects",
                        "Only bytes",
                        "Only filenames",
                        "Only integers"
                    ]
                }
            ],
            "hard": [
                {
                    "q": "Which block catches terminating errors?",
                    "a": "catch",
                    "options": [
                        "catch",
                        "foreach",
                        "begin",
                        "param"
                    ]
                }
            ]
        }
    },
    "Assembly": {
        "levels": {
            "easy": [
                {
                    "q": "What commonly stores CPU operands?",
                    "a": "Register",
                    "options": [
                        "Register",
                        "Folder",
                        "URL",
                        "Class"
                    ]
                }
            ],
            "medium": [
                {
                    "q": "What does a jump instruction change?",
                    "a": "Control flow",
                    "options": [
                        "Control flow",
                        "File extension",
                        "Screen size",
                        "User name"
                    ]
                }
            ],
            "hard": [
                {
                    "q": "What does a calling convention define?",
                    "a": "Argument and return handling",
                    "options": [
                        "Argument and return handling",
                        "DNS resolution",
                        "File ownership",
                        "HTML layout"
                    ]
                }
            ]
        }
    },
    "SQL": {
        "levels": {
            "easy": [
                {
                    "q": "Which command reads rows?",
                    "a": "SELECT",
                    "options": [
                        "SELECT",
                        "DELETE",
                        "UPDATE",
                        "DROP"
                    ]
                }
            ],
            "medium": [
                {
                    "q": "Which clause filters groups?",
                    "a": "HAVING",
                    "options": [
                        "HAVING",
                        "WHERE",
                        "ORDER BY",
                        "LIMIT"
                    ]
                }
            ],
            "hard": [
                {
                    "q": "What does an index trade for faster lookup?",
                    "a": "Storage and write overhead",
                    "options": [
                        "Storage and write overhead",
                        "No storage",
                        "No writes",
                        "No schema"
                    ]
                }
            ]
        }
    },
    "HTML": {
        "levels": {
            "easy": [
                {
                    "q": "Which tag creates a paragraph?",
                    "a": "<p>",
                    "options": [
                        "<p>",
                        "<img>",
                        "<br>",
                        "<head>"
                    ]
                }
            ],
            "medium": [
                {
                    "q": "Which attribute describes an image?",
                    "a": "alt",
                    "options": [
                        "alt",
                        "href",
                        "src",
                        "id"
                    ]
                }
            ],
            "hard": [
                {
                    "q": "Which element represents primary navigation?",
                    "a": "<nav>",
                    "options": [
                        "<nav>",
                        "<span>",
                        "<b>",
                        "<i>"
                    ]
                }
            ]
        }
    },
    "CSS": {
        "levels": {
            "easy": [
                {
                    "q": "Which property sets text color?",
                    "a": "color",
                    "options": [
                        "color",
                        "margin",
                        "padding",
                        "display"
                    ]
                }
            ],
            "medium": [
                {
                    "q": "Which layout uses flex containers?",
                    "a": "Flexbox",
                    "options": [
                        "Flexbox",
                        "SQL",
                        "DOM",
                        "HTTP"
                    ]
                }
            ],
            "hard": [
                {
                    "q": "What does specificity resolve?",
                    "a": "Competing selector rules",
                    "options": [
                        "Competing selector rules",
                        "Network latency",
                        "File encoding",
                        "CPU speed"
                    ]
                }
            ]
        }
    },
    "Haskell": {
        "levels": {
            "easy": [
                {
                    "q": "Which keyword starts a local binding?",
                    "a": "let",
                    "options": [
                        "let",
                        "var",
                        "def",
                        "mut"
                    ]
                }
            ],
            "medium": [
                {
                    "q": "What is a pure function?",
                    "a": "No observable side effects",
                    "options": [
                        "No observable side effects",
                        "Always random",
                        "Always recursive",
                        "Always IO"
                    ]
                }
            ],
            "hard": [
                {
                    "q": "What does Maybe represent?",
                    "a": "Optional values",
                    "options": [
                        "Optional values",
                        "Threads",
                        "Files",
                        "Integers only"
                    ]
                }
            ]
        }
    },
    "Elixir": {
        "levels": {
            "easy": [
                {
                    "q": "Which keyword defines a public function?",
                    "a": "def",
                    "options": [
                        "def",
                        "fn",
                        "func",
                        "var"
                    ]
                }
            ],
            "medium": [
                {
                    "q": "What runs isolated concurrent tasks?",
                    "a": "Processes",
                    "options": [
                        "Processes",
                        "HTML tags",
                        "SQL rows",
                        "Files"
                    ]
                }
            ],
            "hard": [
                {
                    "q": "What does a supervisor do?",
                    "a": "Restarts children according to strategy",
                    "options": [
                        "Restarts children according to strategy",
                        "Encrypts disks",
                        "Compiles CSS",
                        "Routes DNS"
                    ]
                }
            ]
        }
    },
    "Zig": {
        "levels": {
            "easy": [
                {
                    "q": "Which keyword declares an immutable binding?",
                    "a": "const",
                    "options": [
                        "const",
                        "var",
                        "let",
                        "def"
                    ]
                }
            ],
            "medium": [
                {
                    "q": "What does try propagate?",
                    "a": "Errors",
                    "options": [
                        "Errors",
                        "Comments",
                        "Imports",
                        "Loops"
                    ]
                }
            ],
            "hard": [
                {
                    "q": "What does comptime enable?",
                    "a": "Compile-time evaluation",
                    "options": [
                        "Compile-time evaluation",
                        "Runtime only IO",
                        "Automatic GC",
                        "HTML rendering"
                    ]
                }
            ]
        }
    },
    "Solidity": {
        "levels": {
            "easy": [
                {
                    "q": "Which keyword declares a smart contract?",
                    "a": "contract",
                    "options": [
                        "contract",
                        "class",
                        "def",
                        "package"
                    ]
                }
            ],
            "medium": [
                {
                    "q": "What is msg.sender?",
                    "a": "Immediate caller address",
                    "options": [
                        "Immediate caller address",
                        "Block number",
                        "Gas price",
                        "Token supply"
                    ]
                }
            ],
            "hard": [
                {
                    "q": "What helps prevent reentrancy?",
                    "a": "Checks-effects-interactions",
                    "options": [
                        "Checks-effects-interactions",
                        "Public secrets",
                        "Removing validation",
                        "Ignoring calls"
                    ]
                }
            ]
        }
    },
    "Julia": {
        "levels": {
            "easy": [
                {
                    "q": "Which keyword starts a function definition?",
                    "a": "function",
                    "options": [
                        "function",
                        "def",
                        "func",
                        "fn"
                    ]
                }
            ],
            "medium": [
                {
                    "q": "What is multiple dispatch based on?",
                    "a": "Argument types",
                    "options": [
                        "Argument types",
                        "File names",
                        "User names",
                        "Comments"
                    ]
                }
            ],
            "hard": [
                {
                    "q": "What can type instability hinder?",
                    "a": "Compiler optimization",
                    "options": [
                        "Compiler optimization",
                        "Keyboard input",
                        "DNS lookup",
                        "File naming"
                    ]
                }
            ]
        }
    },
    "MATLAB": {
        "levels": {
            "easy": [
                {
                    "q": "Which symbol begins a comment?",
                    "a": "%",
                    "options": [
                        "%",
                        "#",
                        "//",
                        ";"
                    ]
                }
            ],
            "medium": [
                {
                    "q": "Which operator multiplies arrays elementwise?",
                    "a": ".*",
                    "options": [
                        ".*",
                        "*",
                        "^",
                        "&&"
                    ]
                }
            ],
            "hard": [
                {
                    "q": "What does preallocation reduce?",
                    "a": "Repeated memory allocation",
                    "options": [
                        "Repeated memory allocation",
                        "Matrix dimensions",
                        "Precision",
                        "All computation"
                    ]
                }
            ]
        }
    },
    "Linux": {
        "icon": "OS",
        "desc": "Linux · Windows · macOS",
        "levels": {
            "easy": [
                {
                    "q": "Which command lists directory contents?",
                    "a": "ls",
                    "options": [
                        "ls",
                        "cd",
                        "pwd",
                        "mkdir"
                    ]
                },
                {
                    "q": "Which command prints the working directory?",
                    "a": "pwd",
                    "options": [
                        "pwd",
                        "cat",
                        "rm",
                        "whoami"
                    ]
                },
                {
                    "q": "Which command creates a directory?",
                    "a": "mkdir",
                    "options": [
                        "mkdir",
                        "touch",
                        "nano",
                        "clear"
                    ]
                },
                {
                    "q": "Which command changes directory?",
                    "a": "cd",
                    "options": [
                        "cd",
                        "ls",
                        "cat",
                        "echo"
                    ]
                },
                {
                    "q": "Which command prints the current username?",
                    "a": "whoami",
                    "options": [
                        "whoami",
                        "ls",
                        "ping",
                        "date"
                    ]
                },
                {
                    "q": "Which command displays a text file?",
                    "a": "cat",
                    "options": [
                        "cat",
                        "mkdir",
                        "cd",
                        "reboot"
                    ]
                },
                {
                    "q": "Which account has UID 0?",
                    "a": "root",
                    "options": [
                        "root",
                        "guest",
                        "nobody",
                        "daemon"
                    ]
                },
                {
                    "q": "Which command creates an empty file if absent?",
                    "a": "touch",
                    "options": [
                        "touch",
                        "pwd",
                        "ls",
                        "cd"
                    ]
                },
                {
                    "q": "Which command clears the terminal display?",
                    "a": "clear",
                    "options": [
                        "clear",
                        "clean",
                        "exit",
                        "delete"
                    ]
                },
                {
                    "q": "Which command lists file permissions?",
                    "a": "ls -l",
                    "options": [
                        "ls -l",
                        "cd -l",
                        "pwd -l",
                        "mkdir -l"
                    ]
                }
            ],
            "medium": [
                {
                    "q": "Linux-ում chmod-ի նպատակը։",
                    "a": "Թույլտվությունների փոփոխում",
                    "options": [
                        "Թույլտվությունների փոփոխում",
                        "Ֆայլի տպում",
                        "IP հասցեի ստացում",
                        "Ծրագրի թարգմանում"
                    ]
                },
                {
                    "q": "Process-ը ի՞նչ է։",
                    "a": "Գործարկվող ծրագրի օրինակ",
                    "options": [
                        "Գործարկվող ծրագրի օրինակ",
                        "Միայն ֆայլ",
                        "Միայն folder",
                        "Ցանցային հասցե"
                    ]
                },
                {
                    "q": "Ո՞րն է Windows-ի սովորական ֆայլային համակարգը։",
                    "a": "NTFS",
                    "options": [
                        "NTFS",
                        "HTML",
                        "TCP",
                        "JSON"
                    ]
                }
            ],
            "hard": [
                {
                    "q": "Virtual memory-ն ինչի՞ համար է։",
                    "a": "Հիշողության հասցեների աբստրակցիա",
                    "options": [
                        "Հիշողության հասցեների աբստրակցիա",
                        "DNS cache",
                        "GPU գույն",
                        "Ֆայլի գաղտնագրում միայն"
                    ]
                },
                {
                    "q": "Kernel mode-ի հատկությունը։",
                    "a": "Արտոնյալ համակարգային գործողություններ",
                    "options": [
                        "Արտոնյալ համակարգային գործողություններ",
                        "Միայն վեբ էջեր",
                        "Միայն տեքստ",
                        "Ոչ մի հիշողություն"
                    ]
                },
                {
                    "q": "Process isolation-ի նպատակը։",
                    "a": "Գործընթացների հիշողության տարանջատում",
                    "options": [
                        "Գործընթացների հիշողության տարանջատում",
                        "Բոլոր ֆայլերի ջնջում",
                        "Ցանցի արագացում",
                        "Էկրանի պայծառություն"
                    ]
                }
            ]
        }
    },
    "Linux Mint": {
        "levels": {
            "easy": [
                {
                    "q": "Which desktop is commonly associated with Mint?",
                    "a": "Cinnamon",
                    "options": [
                        "Cinnamon",
                        "Finder",
                        "Explorer",
                        "Aqua"
                    ]
                }
            ],
            "medium": [
                {
                    "q": "Which package manager is used in its Ubuntu-based edition?",
                    "a": "APT",
                    "options": [
                        "APT",
                        "pacman",
                        "dnf",
                        "brew"
                    ]
                }
            ],
            "hard": [
                {
                    "q": "What helps restore system snapshots?",
                    "a": "Timeshift",
                    "options": [
                        "Timeshift",
                        "grep",
                        "echo",
                        "cat"
                    ]
                }
            ]
        }
    },
    "macOS": {
        "levels": {
            "easy": [
                {
                    "q": "Which shell is default on modern macOS?",
                    "a": "zsh",
                    "options": [
                        "zsh",
                        "cmd",
                        "fish",
                        "PowerShell"
                    ]
                }
            ],
            "medium": [
                {
                    "q": "Which command lists files?",
                    "a": "ls",
                    "options": [
                        "ls",
                        "dironly",
                        "format",
                        "shutdown"
                    ]
                }
            ],
            "hard": [
                {
                    "q": "What is SIP designed to protect?",
                    "a": "System integrity",
                    "options": [
                        "System integrity",
                        "Browser cookies",
                        "Screen brightness",
                        "Wi-Fi speed"
                    ]
                }
            ]
        }
    },
    "Ubuntu": {
        "levels": {
            "easy": [
                {
                    "q": "Which package tool installs deb packages?",
                    "a": "apt",
                    "options": [
                        "apt",
                        "dnf",
                        "pacman",
                        "brew"
                    ]
                }
            ],
            "medium": [
                {
                    "q": "Which command updates package metadata?",
                    "a": "apt update",
                    "options": [
                        "apt update",
                        "apt clean",
                        "ls",
                        "cd"
                    ]
                }
            ],
            "hard": [
                {
                    "q": "What is an LTS release?",
                    "a": "Long-term support release",
                    "options": [
                        "Long-term support release",
                        "Live terminal shell",
                        "Local text service",
                        "Low traffic server"
                    ]
                }
            ]
        }
    },
    "Debian": {
        "levels": {
            "easy": [
                {
                    "q": "Which package format does Debian use?",
                    "a": ".deb",
                    "options": [
                        ".deb",
                        ".rpm",
                        ".exe",
                        ".dmg"
                    ]
                }
            ],
            "medium": [
                {
                    "q": "Which command refreshes APT metadata?",
                    "a": "apt update",
                    "options": [
                        "apt update",
                        "apt clean",
                        "ls",
                        "pwd"
                    ]
                }
            ],
            "hard": [
                {
                    "q": "What does Debian stable prioritize?",
                    "a": "Reliability",
                    "options": [
                        "Reliability",
                        "Newest packages always",
                        "Only games",
                        "No updates"
                    ]
                }
            ]
        }
    },
    "Kali Linux": {
        "levels": {
            "easy": [
                {
                    "q": "What is Kali designed for?",
                    "a": "Security testing",
                    "options": [
                        "Security testing",
                        "Photo editing",
                        "Office only",
                        "Music production"
                    ]
                }
            ],
            "medium": [
                {
                    "q": "Where should security tools be tested?",
                    "a": "Authorized labs",
                    "options": [
                        "Authorized labs",
                        "Any public host",
                        "Unapproved networks",
                        "Random devices"
                    ]
                }
            ],
            "hard": [
                {
                    "q": "Why isolate a security lab?",
                    "a": "Limit unintended impact",
                    "options": [
                        "Limit unintended impact",
                        "Bypass consent",
                        "Hide identity",
                        "Disable logging"
                    ]
                }
            ]
        }
    },
    "Fedora": {
        "levels": {
            "easy": [
                {
                    "q": "Which package manager is standard?",
                    "a": "dnf",
                    "options": [
                        "dnf",
                        "apt",
                        "pacman",
                        "brew"
                    ]
                }
            ],
            "medium": [
                {
                    "q": "Which security framework is enabled by default?",
                    "a": "SELinux",
                    "options": [
                        "SELinux",
                        "SIP",
                        "BitLocker",
                        "Gatekeeper"
                    ]
                }
            ],
            "hard": [
                {
                    "q": "What does enforcing mode do?",
                    "a": "Enforces SELinux policy",
                    "options": [
                        "Enforces SELinux policy",
                        "Disables policy",
                        "Deletes logs",
                        "Stops networking"
                    ]
                }
            ]
        }
    },
    "Arch Linux": {
        "levels": {
            "easy": [
                {
                    "q": "Which package manager is used?",
                    "a": "pacman",
                    "options": [
                        "pacman",
                        "apt",
                        "dnf",
                        "brew"
                    ]
                }
            ],
            "medium": [
                {
                    "q": "What release model does Arch use?",
                    "a": "Rolling release",
                    "options": [
                        "Rolling release",
                        "Annual only",
                        "Fixed LTS only",
                        "No updates"
                    ]
                }
            ],
            "hard": [
                {
                    "q": "What does a full system upgrade help avoid?",
                    "a": "Partial upgrade incompatibility",
                    "options": [
                        "Partial upgrade incompatibility",
                        "All bugs",
                        "All disk usage",
                        "All configuration"
                    ]
                }
            ]
        }
    },
    "Parrot OS": {
        "levels": {
            "easy": [
                {
                    "q": "What is a common focus of Parrot?",
                    "a": "Security and privacy",
                    "options": [
                        "Security and privacy",
                        "Video games only",
                        "Spreadsheet only",
                        "Music only"
                    ]
                }
            ],
            "medium": [
                {
                    "q": "Which package family is it based on?",
                    "a": "Debian",
                    "options": [
                        "Debian",
                        "Arch",
                        "Fedora",
                        "FreeBSD"
                    ]
                }
            ],
            "hard": [
                {
                    "q": "Why use isolated test networks?",
                    "a": "Contain testing impact",
                    "options": [
                        "Contain testing impact",
                        "Ignore permission",
                        "Disable updates",
                        "Expose secrets"
                    ]
                }
            ]
        }
    },
    "FreeBSD": {
        "levels": {
            "easy": [
                {
                    "q": "What family is FreeBSD part of?",
                    "a": "BSD",
                    "options": [
                        "BSD",
                        "Windows",
                        "Linux distributions",
                        "Android"
                    ]
                }
            ],
            "medium": [
                {
                    "q": "Which tool manages binary packages?",
                    "a": "pkg",
                    "options": [
                        "pkg",
                        "apt",
                        "dnf",
                        "pacman"
                    ]
                }
            ],
            "hard": [
                {
                    "q": "What is a jail used for?",
                    "a": "OS-level isolation",
                    "options": [
                        "OS-level isolation",
                        "Disk formatting",
                        "Text editing",
                        "Image rendering"
                    ]
                }
            ]
        }
    },
    "Cybersecurity": {
        "icon": "SEC",
        "desc": "Պաշտպանություն և անվտանգություն",
        "levels": {
            "easy": [
                {
                    "q": "MFA-ն ի՞նչ է։",
                    "a": "Բազմագործոն նույնականացում",
                    "options": [
                        "Բազմագործոն նույնականացում",
                        "Ֆայլային համակարգ",
                        "Ծրագրավորման լեզու",
                        "Վեբ սերվեր"
                    ]
                },
                {
                    "q": "Phishing-ը ի՞նչ է։",
                    "a": "Խաբեությամբ տվյալներ ստանալու փորձ",
                    "options": [
                        "Խաբեությամբ տվյալներ ստանալու փորձ",
                        "Կոդի ձևավորում",
                        "Տվյալների backup",
                        "OS update"
                    ]
                },
                {
                    "q": "HTTPS-ը պաշտպանում է հիմնականում ի՞նչը։",
                    "a": "Փոխանցվող տվյալները",
                    "options": [
                        "Փոխանցվող տվյալները",
                        "Մոնիտորը",
                        "Ստեղնաշարը",
                        "Մարտկոցը"
                    ]
                }
            ],
            "medium": [
                {
                    "q": "Least privilege սկզբունքը։",
                    "a": "Միայն անհրաժեշտ իրավունքներ",
                    "options": [
                        "Միայն անհրաժեշտ իրավունքներ",
                        "Բոլորին admin իրավունք",
                        "Անջատել գաղտնաբառերը",
                        "Բոլոր տվյալները հրապարակել"
                    ]
                },
                {
                    "q": "Hashing-ը սովորաբար ի՞նչ է։",
                    "a": "Միակողմանի փոխակերպում",
                    "options": [
                        "Միակողմանի փոխակերպում",
                        "Երկկողմանի գաղտնագրում պարտադիր",
                        "Ֆայլի սեղմում",
                        "DNS հարցում"
                    ]
                },
                {
                    "q": "SQL injection-ի կանխարգելման լավ միջոցը։",
                    "a": "Parameterized queries",
                    "options": [
                        "Parameterized queries",
                        "CSS փոփոխում",
                        "Ավելի երկար URL",
                        "Կոճակի գույն"
                    ]
                }
            ],
            "hard": [
                {
                    "q": "Threat modeling-ի նպատակը։",
                    "a": "Ռիսկերի համակարգված բացահայտում",
                    "options": [
                        "Ռիսկերի համակարգված բացահայտում",
                        "Բոլոր լոգերի ջնջում",
                        "Անվտանգության անջատում",
                        "Միայն UI դիզայն"
                    ]
                },
                {
                    "q": "Defense in depth-ը ի՞նչ է։",
                    "a": "Պաշտպանության բազմաթիվ շերտեր",
                    "options": [
                        "Պաշտպանության բազմաթիվ շերտեր",
                        "Միայն մեկ գաղտնաբառ",
                        "Միայն firewall",
                        "Միայն backup"
                    ]
                },
                {
                    "q": "Password storage-ի լավ մոտեցումը։",
                    "a": "Salt և Argon2id",
                    "options": [
                        "Salt և Argon2id",
                        "Պարզ տեքստ",
                        "Base64 միայն",
                        "MD5 առանց salt"
                    ]
                }
            ]
        }
    },
    "Networking": {
        "levels": {
            "easy": [
                {
                    "q": "What does DNS resolve?",
                    "a": "Domain names to records",
                    "options": [
                        "Domain names to records",
                        "Images",
                        "Passwords",
                        "Source code"
                    ]
                }
            ],
            "medium": [
                {
                    "q": "Which protocol provides reliable ordered delivery?",
                    "a": "TCP",
                    "options": [
                        "TCP",
                        "UDP",
                        "ARP",
                        "ICMP"
                    ]
                }
            ],
            "hard": [
                {
                    "q": "What does CIDR specify?",
                    "a": "Network prefix length",
                    "options": [
                        "Network prefix length",
                        "Browser version",
                        "CPU speed",
                        "File format"
                    ]
                }
            ]
        }
    },
    "DevOps": {
        "icon": "OPS",
        "desc": "Git · Docker · AWS · CI/CD",
        "levels": {
            "easy": [
                {
                    "q": "Git-ը ինչի՞ համար է։",
                    "a": "Կոդի տարբերակների կառավարում",
                    "options": [
                        "Կոդի տարբերակների կառավարում",
                        "Նկարների խմբագրում",
                        "ՕՀ տեղադրում",
                        "Գաղտնաբառերի ստեղծում"
                    ]
                },
                {
                    "q": "AWS EC2-ը ի՞նչ է տրամադրում։",
                    "a": "Վիրտուալ հաշվարկային սերվերներ",
                    "options": [
                        "Վիրտուալ հաշվարկային սերվերներ",
                        "Տեքստային խմբագրիչ",
                        "CSS framework",
                        "Ծրագրավորման լեզու"
                    ]
                },
                {
                    "q": "Docker-ը ինչի՞ հետ է կապված։",
                    "a": "Containers",
                    "options": [
                        "Containers",
                        "Տառատեսակներ",
                        "Էկրանի գույներ",
                        "Excel"
                    ]
                }
            ],
            "medium": [
                {
                    "q": "CI-ն ինչի՞ համար է։",
                    "a": "Փոփոխությունների հաճախակի ինտեգրում և թեստավորում",
                    "options": [
                        "Փոփոխությունների հաճախակի ինտեգրում և թեստավորում",
                        "Միայն նկարներ",
                        "Ձեռքով գաղտնագրում",
                        "DNS ջնջում"
                    ]
                },
                {
                    "q": "git commit-ը ի՞նչ է անում։",
                    "a": "Գրանցում է staged փոփոխությունները",
                    "options": [
                        "Գրանցում է staged փոփոխությունները",
                        "Միշտ հրապարակում է GitHub-ում",
                        "Ջնջում է branch-ը",
                        "Ստեղծում է VM"
                    ]
                },
                {
                    "q": "Infrastructure as Code-ի օրինակ։",
                    "a": "Terraform",
                    "options": [
                        "Terraform",
                        "CSS",
                        "Photoshop",
                        "HTML միայն"
                    ]
                }
            ],
            "hard": [
                {
                    "q": "Kubernetes Deployment-ի նպատակը։",
                    "a": "Pod-երի ցանկալի վիճակի կառավարում",
                    "options": [
                        "Pod-երի ցանկալի վիճակի կառավարում",
                        "DNS-ի մշտական անջատում",
                        "Միայն ֆայլի անուն",
                        "CPU արտադրում"
                    ]
                },
                {
                    "q": "Blue-green deployment-ը ինչ է։",
                    "a": "Երկու միջավայրերի միջև traffic-ի տեղափոխում",
                    "options": [
                        "Երկու միջավայրերի միջև traffic-ի տեղափոխում",
                        "Գույնի փոփոխություն",
                        "Git branch ջնջում",
                        "Միայն backup"
                    ]
                },
                {
                    "q": "Idempotency-ն ի՞նչ է նշանակում։",
                    "a": "Կրկնվող գործողությունը չի փոխում արդեն ստացված ցանկալի վիճակը",
                    "options": [
                        "Կրկնվող գործողությունը չի փոխում արդեն ստացված ցանկալի վիճակը",
                        "Ամեն անգամ նոր արդյունք",
                        "Միշտ սխալ",
                        "Միայն մեկ գործարկում"
                    ]
                }
            ]
        }
    },
    "AWS": {
        "levels": {
            "easy": [
                {
                    "q": "What service provides virtual machines?",
                    "a": "EC2",
                    "options": [
                        "EC2",
                        "S3",
                        "Route 53",
                        "IAM"
                    ]
                }
            ],
            "medium": [
                {
                    "q": "What does IAM manage?",
                    "a": "Identity and access",
                    "options": [
                        "Identity and access",
                        "Image editing",
                        "CPU temperature",
                        "HTML layout"
                    ]
                }
            ],
            "hard": [
                {
                    "q": "What principle limits IAM permissions?",
                    "a": "Least privilege",
                    "options": [
                        "Least privilege",
                        "Public access",
                        "Shared root keys",
                        "Wildcard permissions"
                    ]
                }
            ]
        }
    },
    "Docker": {
        "levels": {
            "easy": [
                {
                    "q": "What is a container image?",
                    "a": "Packaged filesystem and metadata",
                    "options": [
                        "Packaged filesystem and metadata",
                        "Physical server",
                        "SQL query",
                        "Network cable"
                    ]
                }
            ],
            "medium": [
                {
                    "q": "What maps host ports to containers?",
                    "a": "Port publishing",
                    "options": [
                        "Port publishing",
                        "Git commit",
                        "DNS record",
                        "File rename"
                    ]
                }
            ],
            "hard": [
                {
                    "q": "What does a multi-stage build reduce?",
                    "a": "Final image size",
                    "options": [
                        "Final image size",
                        "All network latency",
                        "All CPU use",
                        "All logs"
                    ]
                }
            ]
        }
    },
    "Kubernetes": {
        "levels": {
            "easy": [
                {
                    "q": "What is its smallest deployable unit?",
                    "a": "Pod",
                    "options": [
                        "Pod",
                        "Node",
                        "Cluster",
                        "Namespace"
                    ]
                }
            ],
            "medium": [
                {
                    "q": "What maintains desired replica count?",
                    "a": "Deployment",
                    "options": [
                        "Deployment",
                        "Secret",
                        "ConfigMap",
                        "Ingress"
                    ]
                }
            ],
            "hard": [
                {
                    "q": "What does a readiness probe control?",
                    "a": "Whether a pod receives service traffic",
                    "options": [
                        "Whether a pod receives service traffic",
                        "Disk formatting",
                        "Image building",
                        "Git history"
                    ]
                }
            ]
        }
    },
    "Git": {
        "levels": {
            "easy": [
                {
                    "q": "Which command records staged changes?",
                    "a": "git commit",
                    "options": [
                        "git commit",
                        "git clone",
                        "git status",
                        "git diff"
                    ]
                }
            ],
            "medium": [
                {
                    "q": "Which command creates a local copy of a remote repository?",
                    "a": "git clone",
                    "options": [
                        "git clone",
                        "git log",
                        "git add",
                        "git tag"
                    ]
                }
            ],
            "hard": [
                {
                    "q": "What does rebase do?",
                    "a": "Replays commits onto a new base",
                    "options": [
                        "Replays commits onto a new base",
                        "Deletes every branch",
                        "Uploads secrets",
                        "Formats disk"
                    ]
                }
            ]
        }
    },
    "GitHub": {
        "levels": {
            "easy": [
                {
                    "q": "What hosts Git repositories?",
                    "a": "GitHub",
                    "options": [
                        "GitHub",
                        "DNS",
                        "SSH",
                        "CPU"
                    ]
                }
            ],
            "medium": [
                {
                    "q": "What proposes changes for review?",
                    "a": "Pull request",
                    "options": [
                        "Pull request",
                        "Password",
                        "IP address",
                        "Image file"
                    ]
                }
            ],
            "hard": [
                {
                    "q": "What can protect a main branch?",
                    "a": "Required reviews and checks",
                    "options": [
                        "Required reviews and checks",
                        "Public tokens",
                        "Disabled checks",
                        "Shared passwords"
                    ]
                }
            ]
        }
    },
    "Terraform": {
        "levels": {
            "easy": [
                {
                    "q": "What is Terraform used for?",
                    "a": "Infrastructure as code",
                    "options": [
                        "Infrastructure as code",
                        "Image editing",
                        "Music playback",
                        "Text translation"
                    ]
                }
            ],
            "medium": [
                {
                    "q": "Which command previews proposed changes?",
                    "a": "terraform plan",
                    "options": [
                        "terraform plan",
                        "terraform fmt",
                        "terraform version",
                        "terraform output"
                    ]
                }
            ],
            "hard": [
                {
                    "q": "Why protect state files?",
                    "a": "They can contain sensitive data",
                    "options": [
                        "They can contain sensitive data",
                        "They are always empty",
                        "They are images",
                        "They contain only comments"
                    ]
                }
            ]
        }
    }
};
