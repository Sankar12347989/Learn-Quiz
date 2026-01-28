from django.core.management.base import BaseCommand
from django.utils.text import slugify
from core.models import Subject, Quiz, Question, Choice

SUBJECTS = [
  "Python Basics","Advanced Python","Django Fundamentals","Django ORM","REST APIs",
  "JavaScript Essentials","ES6+ Features","React Basics","Node.js Intro","TypeScript",
  "HTML5","CSS3","Flexbox & Grid","Accessibility","Responsive Design",
  "Data Structures","Algorithms","SQL & SQLite","Git & GitHub","Testing Basics",
  "OOP Concepts","Design Patterns","Security Basics","DevOps Intro","Cloud Basics"]

LEARN = """This lesson introduces core concepts, best practices, and practical tips.
You will learn definitions, examples, and common pitfalls, followed by hands-on explanations.
Review the notes carefully before attempting the quiz."""

QUIZ_DATA = {
    "Python Basics": [
        ("File extension for Python?", ["py","js","html","exe"], 0),
        ("Keyword to define function?", ["func","define","def","function"], 2),
        ("Immutable type?", ["list","dict","set","tuple"], 3),
        ("print(2**3) outputs?", ["6","8","9","Error"], 1),
        ("What is None?", ["String","Null object","Boolean","Integer"], 1),
        ("Floor division operator?", ["//","/","%","**"], 0),
        ("PEP 8 refers to?", ["Style guide","Package manager","Interpreter","Debugger"], 0),
        ("Keyword to handle exceptions?", ["catch","error","except","try"], 2),
    ],
    "Advanced Python": [
        ("What is a generator?", ["Returns list","Uses yield","Class","Module"], 1),
        ("Purpose of decorators?", ["Modify functions","Create loops","Handle errors","None"], 0),
        ("What is GIL?", ["Global Interpreter Lock","Inline Logic","Interface Layer","None"], 0),
        ("Async support module?", ["asyncio","threading","multiprocessing","time"], 0),
        ("Dataclasses introduced in?", ["2.7","3.7","3.4","3.9"], 1),
        ("Metaclasses control?", ["Object creation","Class creation","Module import","None"], 1),
        ("Define async function?", ["async","await","def","lambda"], 0),
        ("Context managers used for?", ["Loops","File handling","Exceptions","None"], 1),
    ],
    "Django Fundamentals": [
        ("Default DB?", ["MySQL","SQLite","Postgres","Oracle"], 1),
        ("Settings file?", ["views.py","settings.py","urls.py","models.py"], 1),
        ("Auth app?", ["django.contrib.auth","django.contrib.admin","django.contrib.sessions","None"], 0),
        ("CSRF prevents?", ["SQL Injection","Cross-Site Request Forgery","XSS","None"], 1),
        ("Templates path?", ["static/","templates/","media/","None"], 1),
        ("Start project command?", ["django-admin startproject","runserver","startapp","None"], 0),
        ("URL mapping file?", ["urls.py","views.py","models.py","settings.py"], 0),
        ("Render templates function?", ["render()","redirect()","HttpResponse()","None"], 0),
    ],
    "Django ORM": [
        ("One-to-many field?", ["ManyToManyField","ForeignKey","OneToOneField","CharField"], 1),
        ("Retrieve all objects?", ["Model.objects.all()","Model.all()","Model.get()","None"], 0),
        ("Filter objects?", ["Model.objects.filter()","Model.filter()","Model.query()","None"], 0),
        ("Save object?", ["save()","create()","update()","None"], 0),
        ("Delete object?", ["delete()","remove()","drop()","None"], 0),
        ("Optimize queries?", ["select_related","prefetch_related","aggregate","None"], 1),
        ("Auto increment field?", ["AutoField","IntegerField","BigIntegerField","None"], 0),
        ("Exact match lookup?", ["exact","contains","startswith","None"], 0),
    ],
    "REST APIs": [
        ("Protocol used?", ["HTTP","FTP","SMTP","None"], 0),
        ("Idempotent method?", ["POST","PUT","PATCH","None"], 1),
        ("404 means?", ["200","400","404","500"], 2),
        ("Common format?", ["XML","JSON","CSV","None"], 1),
        ("Retrieve data?", ["GET","POST","DELETE","None"], 0),
        ("Delete resource?", ["DELETE","REMOVE","DROP","None"], 0),
        ("Content type header?", ["Content-Type","Accept","Auth","None"], 0),
        ("REST principle?", ["Statelessness","Stateful","Session","None"], 0),
    ],
    "JavaScript Essentials": [
        ("Declare variable?", ["var","let","const","All"], 3),
        ("typeof null?", ["null","object","undefined","None"], 1),
        ("Strict equality?", ["==","===","!=","None"], 1),
        ("Log output?", ["console.log","print","echo","None"], 0),
        ("Mutable type?", ["Number","String","Object","Boolean"], 2),
        ("Loop arrays?", ["for","forEach","map","All"], 3),
        ("Falsy value?", ["0","''","null","All"], 3),
        ("Define function?", ["func","function","def","None"], 1),
    ],
    "ES6+ Features": [
        ("Template literals?", ["'","\"","`","None"], 2),
        ("Arrow functions introduced?", ["ES5","ES6","ES7","None"], 1),
        ("Block scope keyword?", ["var","let","const","None"], 1),
        ("Default params syntax?", ["param=val","param:val","param->val","None"], 0),
        ("Spread operator?", ["...","++","**","None"], 0),
        ("Create promise?", ["Promise.create","new Promise","Promise()","None"], 1),
        ("Iterate iterable?", ["for-of","for-in","while","None"], 0),
        ("Import modules?", ["import","require","include","None"], 0),
    ],
    "React Basics": [
        ("JSX?", ["JavaScript XML","Java Syntax","JSON XML","None"], 0),
        ("Hook for state?", ["useState","useEffect","useContext","None"], 0),
        ("List item key?", ["id","key","value","None"], 1),
        ("Component types?", ["Class","Function","Both","None"], 2),
        ("Side effects hook?", ["useEffect","useState","useRef","None"], 0),
        ("Props are?", ["Mutable","Immutable","Both","None"], 1),
        ("Create app command?", ["npx create-react-app","npm start","npm install","None"], 0),
        ("Root component file?", ["index.js","App.js","main.js","None"], 1),
    ],
    "Node.js Intro": [
        ("Built on?", ["V8","SpiderMonkey","Rhino","None"], 0),
        ("Package manager?", ["pip","npm","yarn","None"], 1),
        ("HTTP module?", ["http","fs","path","None"], 0),
        ("Read file?", ["fs.readFile","file.read","read()","None"], 0),
        ("Best apps?", ["Real-time","Batch","Desktop","None"], 0),
        ("Export module?", ["export","module.exports","require","None"], 1),
        ("Log console?", ["console.log","print","echo","None"], 0),
        ("Start app?", ["node app.js","npm start","run","None"], 0),
    ],
    "TypeScript": [
        ("TypeScript adds?", ["Static typing","Dynamic typing","No typing","None"], 0),
        ("Extension?", ["ts","js","tsx","All"], 3),
        ("Define interface?", ["interface","class","struct","None"], 0),
        ("Optional property symbol?", ["?","!","*","None"], 0),
        ("Compiler command?", ["tsc","npm","node","None"], 0),
        ("Union type?", ["|","&","*","None"], 0),
        ("Any type?", ["any","unknown","void","None"], 0),
        ("Namespace keyword?", ["namespace","module","package","None"], 0),
    ],
    "HTML5": [
        ("HTML stands for?", ["HyperText Markup Language","HighText Machine Language","HyperTool Multi Language","None"], 0),
        ("Paragraph tag?", ["<div>","<p>","<section>","<span>"], 1),
        ("Image tag?", ["<img>","<image>","<src>","<pic>"], 0),
        ("Alt attribute?", ["alt","src","title","href"], 0),
        ("Hyperlink tag?", ["<a>","<link>","<href>","<url>"], 0),
        ("Table tag?", ["<table>","<tab>","<tr>","<td>"], 0),
        ("List item tag?", ["<li>","<ul>","<ol>","<list>"], 0),
        ("Line break tag?", ["<br>","<lb>","<break>","<newline>"], 0),
    ],
    "CSS3": [
        ("CSS stands for?", ["Cascading Style Sheets","Creative Style System","Colorful Style Syntax","None"], 0),
        ("Text color property?", ["color","background","font","None"], 0),
        ("Enable Flexbox?", ["display:flex","flex","grid","None"], 0),
        ("Enable Grid?", ["display:grid","grid-template","columns","None"], 0),
        ("Class selector?", [".class","#id","element","None"], 0),
        ("ID selector?", ["#id",".class","element","None"], 0),
        ("Margin property?", ["margin","padding","border","None"], 0),
        ("Font size property?", ["font-size","text-size","size","None"], 0),
        ],
    "Flexbox & Grid": [
        ("Flex container property?", ["display:flex","flex-direction","justify-content","None"], 0),
        ("Align items property?", ["align-items","justify-items","place-items","None"],   0),
        ("Grid container property?", ["display:grid","grid-template","grid-area","None"], 0),
        ("Define grid rows?", ["grid-template-rows","grid-rows","grid-area","None"], 0),
        ("Justify content property?", ["justify-content","align-content","place-content","None"], 0),
        ("Flex direction property?", ["flex-direction","flex-wrap","flex-flow","None"], 0),
        ("Grid gap property?", ["grid-gap","gap","grid-spacing","None"], 0),
        ("Align self property?", ["align-self","justify-self","place-self","None"], 0),
        ],
    "Accessibility": [
        ("Alt text for?", ["Images","Links","Buttons","None"], 0),
        ("ARIA stands for?", ["Accessible Rich Internet Applications","Advanced Rich Internet Apps","Accessible Responsive Internet Apps","None"], 0),
        ("Keyboard navigation?", ["Tab key","Enter key","Space key","None"], 0),
        ("Screen reader use?", ["Read content aloud","Change styles","Navigate pages","None"], 0),
        ("Semantic HTML?", ["Meaningful tags","Styling tags","Scripting tags","None"], 0),
        ("Focus indicator?", ["Outline","Background","Font size","None"], 0),
        ("Color contrast?", ["Text vs Background","Font size vs Color","Image vs Text","None"], 0),
        ("Form labels?", ["<label> tag","<input> tag","<form> tag","None"], 0),
        ],
    "Responsive Design": [
        ("Media queries?", ["@media","@query","@responsive","None"], 0),
        ("Viewport meta tag?", ["<meta name='viewport'>","<meta charset>","<meta http-equiv>","None"], 0),
        ("Flexible images?", ["max-width:100%","width:fixed","height:fixed","None"], 0),
        ("Mobile-first design?", ["Design for mobile first","Design for desktop first","Design for tablet first","None"], 0),
        ("CSS units for responsiveness?", ["em, rem, %","px, pt, cm","in, mm, pc","None"], 0),
        ("Breakpoints define?", ["Screen sizes","Font sizes","Image sizes","None"], 0),
        ("Flexbox for layout?", ["Yes","No","Sometimes","None"], 0),
        ("Grid for layout?", ["Yes","No","Sometimes","None"], 0),
        ],
    "Data Structures": [
        ("List type?", ["Mutable","Immutable","Both","None"], 0),
        ("Tuple type?", ["Immutable","Mutable","Both","None"], 0),
        ("Dictionary key-value?", ["Key-Value pairs","Index-Value pairs","Both","None"], 0),
        ("Set type?", ["Unordered unique items","Ordered items","Both","None"], 0),
        ("Access list item?", ["list[index]","list.key","list.value","None"], 0),
        ("Add dict item?", ["dict[key]=value","dict.add(key,value)","Both","None"], 0),
        ("Remove set item?", ["set.remove(item)","set.delete(item)","Both","None"], 0),
        ("List comprehension?", ["[x for x in iterable]","(x for x in iterable)","{x for x in iterable}","None"], 0),
        ],
    "Algorithms": [
        ("Big O notation?", ["Time complexity","Space complexity","Both","None"], 0),
        ("Binary search requires?", ["Sorted array","Unsorted array","Linked list","None"], 0),
        ("Merge sort type?", ["Divide and conquer","Greedy","Dynamic programming","None"], 0),
        ("Dijkstra's algorithm for?", ["Shortest path","Sorting","Searching","None"], 0),
        ("Recursive function?", ["Calls itself","Calls another function","Both","None"], 0),
        ("Dynamic programming?", ["Overlapping subproblems","Greedy choice","Both","None"], 0),
        ("Hash table uses?", ["Key-value pairs","Index-value pairs","Both","None"], 0),
        ("Graph traversal?", ["BFS and DFS","Dijkstra's only","Both","None"], 0),
        ],
    "SQL & SQLite": [
        ("SQL stands for?", ["Structured Query Language","Simple Query Language","Standard Query Language","None"], 0),
        ("Retrieve data command?", ["SELECT","INSERT","UPDATE","None"], 0),
        ("Filter records clause?", ["WHERE","HAVING","GROUP BY","None"], 0),
        ("Join tables command?", ["JOIN","UNION","INTERSECT","None"], 0),
        ("Create table command?", ["CREATE TABLE","MAKE TABLE","NEW TABLE","None"], 0),
        ("Delete records command?", ["DELETE","REMOVE","DROP","None"], 0),
        ("Update records command?", ["UPDATE","MODIFY","CHANGE","None"], 0),
        ("Sort records clause?", ["ORDER BY","SORT BY","ARRANGE BY","None"], 0),
        ],
    "Git & GitHub": [
        ("Git is?", ["Version control","IDE","Text editor","None"], 0),
        ("Initialize repo command?", ["git init","git start","git create","None"], 0),
        ("Stage changes command?", ["git add","git commit","git push","None"], 0),
        ("Commit changes command?", ["git commit","git add","git push","None"], 0),
        ("Push to remote command?", ["git push","git pull","git fetch","None"], 0),
        ("Clone repo command?", ["git clone","git copy","git download","None"], 0),
        ("Check status command?", ["git status","git check","git info","None"], 0),
        ("Create branch command?", ["git branch","git checkout","git switch","None"], 0),
        ],
    "Testing Basics": [
        ("Unit testing?", ["Test individual units","Test whole system","Both","None"], 0),
        ("Popular Python testing lib?", ["unittest","pytest","nose","None"], 1),
        ("Mocking in tests?", ["Simulate objects","Real objects","Both","None"], 0),
        ("Test case class?", ["unittest.TestCase","unittest.Case","unittest.Test","None"], 0),
        ("Setup method name?", ["setUp","setup","initialize","None"], 0),
        ("Teardown method name?", ["tearDown","teardown","finalize","None"], 0),
        ("Assert equal method?", ["assertEqual","assertEquals","assertEqualTo","None"], 0),
        ("Run tests command?", ["python -m unittest","python test.py","pytest","None"], 0),
        ],
    "OOP Concepts": [
        ("Class definition keyword?", ["class","def","object","None"], 0),  
        ("Instantiate object?", ["obj = Class()","obj = new Class()","obj = Class","None"], 0),
        ("Inheritance keyword?", ["(Parent)","extends","inherits","None"], 0),
        ("Encapsulation means?", ["Hide data","Expose data","Both","None"], 0),
        ("Polymorphism means?", ["Many forms","One form","Both","None"], 0),
        ("Method overriding?", ["Subclass redefines method","Superclass redefines method","Both","None"], 0),
        ("Constructor method?", ["__init__","__new__","__construct__","None"], 0),
        ("Self parameter?", ["Instance reference","Class reference","Both","None"], 0),
        ],
    "Design Patterns": [
        ("Singleton pattern?", ["One instance","Multiple instances","Both","None"], 0),
        ("Factory pattern?", ["Create objects","Destroy objects","Both","None"], 0),
        ("Observer pattern?", ["Event subscription","Event broadcasting","Both","None"], 0),
        ("Decorator pattern?", ["Add behavior","Remove behavior","Both","None"], 0),
        ("Strategy pattern?", ["Encapsulate algorithms","Expose algorithms","Both","None"], 0),
        ("MVC stands for?", ["Model-View-Controller","Model-View-Component","Module-View-Controller","None"], 0),
        ("Adapter pattern?", ["Interface conversion","Data conversion","Both","None"], 0),
        ("Facade pattern?", ["Simplified interface","Complex interface","Both","None"], 0),
        ],
    "Security Basics": [
        ("SQL Injection prevention?", ["Parameterized queries","String concatenation","Both","None"], 0),
        ("XSS prevention?", ["Input sanitization","Output encoding","Both","None"], 2),
        ("CSRF prevention?", ["CSRF tokens","Same-site cookies","Both","None"], 2),
        ("Password hashing?", ["bcrypt","MD5","SHA1","None"], 0),
        ("HTTPS purpose?", ["Encrypt data","Speed up connection","Both","None"], 0),
        ("Two-factor auth?", ["Extra security layer","Faster login","Both","None"], 0),
        ("Secure headers?", ["Content-Security-Policy","X-Frame-Options","Both","None"], 2),
        ("Vulnerability scanning?", ["Identify security flaws","Optimize performance","Both","None"], 0),
        ],
    "DevOps Intro": [
        ("CI stands for?", ["Continuous Integration","Continuous Improvement","Continuous Implementation","None"], 0),
        ("CD stands for?", ["Continuous Deployment","Continuous Development","Continuous Delivery","None"], 2),
        ("Containerization tool?", ["Docker","Kubernetes","Both","None"], 0),
        ("Infrastructure as Code?", ["Automate infrastructure","Manual setup","Both","None"], 0),
        ("Monitoring tool?", ["Prometheus","Jenkins","Both","None"], 0),
        ("Version control system?", ["Git","SVN","Both","None"], 0),
        ("Orchestration tool?", ["Kubernetes","Docker Compose","Both","None"], 0),
        ("Configuration management?", ["Ansible","Puppet","Both","None"], 2),
        ],
    "Cloud Basics": [
        ("IaaS stands for?", ["Infrastructure as a Service","Integration as a Service","Interface as a Service","None"], 0),
        ("PaaS stands for?", ["Platform as a Service","Product as a Service","Both","None"], 0),
        ("SaaS stands for?", ["Software as a Service","Service as a Software","Both","None"], 0),
        ("Cloud deployment models?", ["Public, Private, Hybrid","Public, Private, Community","Public, Private, Shared","None"], 0),
        ("Cloud benefits?", ["Scalability, Cost-efficiency, Flexibility","Scalability, Cost-efficiency, Reliability","Scalability, Cost-efficiency, Availability","None"], 0),
        ("Cloud storage types?", ["Block, File, Object","Block, File, Stream","Block, File, Network","None"], 0),
        ("Cloud security concerns?", ["Data privacy and compliance issues","Data encryption and access control issues","Both of the above","None"], 2),
        ("Cloud migration strategies?", ["Rehosting and Refactoring","Rehosting and Replatforming","Rehosting and Repurchasing","None"], 0),
        ],
}


class Command(BaseCommand):
    help = "Seed 25 subjects with subject-specific quiz questions"

    def handle(self, *args, **kwargs):
        for title in SUBJECTS:
            subject, _ = Subject.objects.get_or_create(
                title=title,
                defaults={
                    'slug': slugify(title),
                    'short_description': f'Learn {title} with clear explanations and a quick quiz.',
                    'learning_content': LEARN,
                }
            )
            quiz, _ = Quiz.objects.get_or_create(subject=subject, title=f'{title} Quiz', order=1)

            if quiz.questions.count() == 0:
                questions = QUIZ_DATA.get(title, [])
                for idx, (qtext, options, correct_idx) in enumerate(questions, start=1):
                    q = Question.objects.create(quiz=quiz, text=qtext, order=idx)
                    for oi, opt in enumerate(options):
                        Choice.objects.create(question=q, text=opt, is_correct=(oi == correct_idx))

        self.stdout.write(self.style.SUCCESS('✅ Seeded subject-specific quizzes.'))