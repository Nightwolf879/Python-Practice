Introduction to OOP: It organizes code around objects. An object contains two things Data, Behaviour.

There are four pillars in OOP they are

1. Encapsulation - Keep data and methods together and controls the access to it.
2. Inheritance - A class reuses and extends to another class.
3. Polymorphism - One interface many forms(same method diff behaviour).
4. Abstraction - Shows what an object does but hides how it does it.

Python OOP

Here everything is an object like in java 'int' is an primitive and 'Integer' is an obj but python has no primitives

We use classes when they help organize ur code not because the lang forces you to.

In py a variable is a name that points to to a obj. This works like java obj reference, except that it applies to everything in py including numbers.

'is' checks identity(like java's '==' on obj) and '==' checks value. This comparison is a very common interview question.

== compares values.

is compares obj reference address.

`a.copy()` gives you a real copy of a.

Interview Questions

1. What is OOP?
2. What are the four pillars of OOP?
3. Is py a purely object-oriented language?
4. What is the difference between is and ==?
5. What are the advantages of OOP?

A class is a blueprint which describes what something should look like but is not the thing.

An object is the thing created based on the blueprint.

Naming convention uses PascalCase the same as java.

Variables and methods use snake_case that's diff from java's camelCase.

`__dict__` used to look attributes of an object cause objects store data in dictionary format.

`del` used to delete attributes

getattr and setattr are handy when the attribute name is stored in a variable.

Python uses elif instead of else if.

Everytime an object is created **init**() is initializes that object and self refers to that particular obj. Its instance attributes belong to that particular obj.

One class --> Multiple objs --> Each obj has its own instance attributes. This is a fundamental concept of OOP.

What is self?
The current instance, passed automatically as the argument to instance methods it's used to access that object's attrs and methods.

Ans self is not a keyword, it's a convention.

Why does py need an explicit self?
self.x clearly separates attributes from local variables, and it reflects how py really works obj.method() is Class.method(obj).

self.x vs x in a method?
self.x is stored on the obj and persists where as x is local and disappears when the method returns.

rule: don't pass in data the obj already holds.

Instance Variable and Class Variables

Instance Variables belong to one obj. Crested with "self.x" every obj has its own copy.
Class variable belongs to the class, defined in the class body(outside method) all objects share one copy it's like java's static field.
You can access a class var with ClassName.var or self.var.
Python checks the object first, then the class if the obj has no such attribute, it falls back to the class variable.
Assigning through an object never changes the class var. 'obj.var = 5' creates a new instance var that hides the class one.
To change the shared value, assign through the class.
Ex: ClassName.var = 5
Use class variables for constants and shared data. As in common data like school name or company name.
Use instances variables for pre-Object data. Like student's name, age or marks.
Basically
Class variable = Shared data
Instance variable = Individual data

Instance Methods:
It is a regular method that takes `self` as its first parameter and works on one boj's data.

if you call it obj.method() py turns it into Class.method(obj).
It can read and change the obj's attributes through self.
It can call other instance methods like self.other_method().
Like all the other methods for it too self has to go first then you can add extra parameters.
It can return a value or just do something.
Methods that only change state usually return `None`.
Instance methods need an object and can access instance data. Class methods get the class and static methods get neither.

Class Method:

A normal method works on one obj but a class method works on the whole class. You mark it with `@classmethod` on the line above 'def'.
Its first parameter is 'cls' this is just like instance method's 'self'. It means "the class itself"
This can be used as an alternative method for creating an object cause we get only one `__init__`. It can also be used for changing class variable, it looks like a static method but it automatically receives the class, so it also works properly for subclasses.
To do constructor overloading in py we use default arguments, or class methods as alternative constructors.
It uses cls() instead of the class name so that subclasses get an obj of their own type.

Static Methods:

It is a plain function that lives inside a class it dosen't have neither 'self' or 'cls'.
It's mark is `@staticmethod` above the 'def' line.
basically it doesn't give name and school directly like 'self' and 'cls' do.
It is used for helper functions that are related to class but don't need any object or class data.
It is a method inside a class that doesn't get self or cls and is defined with `@staticmethod` it behaves like a normal function grouped with the class.

Encapsulation:

Encapsulation means bundling data and methods that work on it into one class, and controlling access to that data so it can't be changed carelessly from outside. The main goal on encapsulation is protection, instead of letting anyone write acc.balance = -5000, you make them go through methods like deposit that check rules first.
In java you enforce this with 'private' fields plus getter and setters. Py had no real 'private' it uses naming conventions instead.
Python trusts in you that you will follow the convention rather than blocking you. Encapsulation is not only about hiding it also about keeping the rules for the data inside the class so even obj stays in a valid state.

Access Modifiers:

Unlike java which has public, private, private keywords but py doesn't have keywords it only has naming conventions.
Public: 'name' no underscore accessible to anywhere this is the default.
Protected: \_name one underscore a convention meaning "internal use for this class and subclasses" this isnt a rule as we know py doesn't enforce rules.
Private: '\_\_name' two underscores py applies name mangling, it renames the attribute to \_ClassName\_\_name"name which makes accidental access from outside fail.
Name mangling is not real security you can still reach it as obj.\_ClassName\_\_name. Names with two underscores on both sides are called dunder methods ans are not mangled.
Mangling exists because it stops a subclass from accidentally overwriting a parent's private attribute.

Getters and Setters(@property):

Before we wrote get_marks() and set_marks() like java it works but callers have to write s.set_marks(90) instead of s.marks = 90
@property gives you the best of both, callers write s.marks and s.marks = 90 like a normal att, but ur getter and setter code runs behind the scenes, so validation still happens.
In py it starts with public attribute and you switch to @property only when you need a rule and callers don't have to change because the syntax runs behind the scenes, so validation still happens.
There are three decorators:

- @property marks the getter
- @name.setter marks the setter
- @name.deleter marks the deleter

The property and stored value are stored with different name property being 'marks' and value being '\_marks' and it lets the method be accessed like an attribute, so you can add logic to attribute access without changing how callers use it.
There are two types of property Read-only property where you write only the getter and if you try to re-assign you will raise AttributeError. Next is the Computes property where a getter that calculates its value from other attributes so it never goes out of date.

Inheritance:

It lets a class(child) reuse the attributes and methods of another class(parent)
put the parent in parenthesis class Dog(Animal):. Here (Parent) is the equivalent to java's extends the child gets everything the parent has and can add its own methods or override parent ones.
if the child has no '**init**' then it uses the parent's '**init**'. In cases where the child denies its own '**init**' the parent doesn't run automatically. You must call it with 'super().**init**(...)'
Every class implicitly inherits from object, the root class(like Java's obj)
isinstance(obj, Parent) is True for the parent and any of its children. issubclass(Dog, Animal) checks classes.

Types of Inheritance:

There are five types of inheritances the first four are about the shape of the class tree and the last is a mix.
Single: one child, one parent. Ex: 'class B(A)'
Multilevel: a chain. 'class C(B) and class B(A).
Hierarchical: one parent, many children. class B(A) and class C(A).
Multiple: one child, many parents. class C(A, B). This isnt allowed for classes in java but python allows it.
Hybrid: a combination of two or more of the above for example hierarchical plus multiple.
py supports all five directly unlike java.
General mistakes made by people is assuming python bans multiple inheritance like java, it allows but must understand MRO(Method Resolution Order) when parents share methods names.
In multilevel inheritance long chains become hard to follow.
In it every "**init**" that exists needs to call "super().**init**()" or the upper levels never get set up.

Method Overriding:

Method Overriding means a child class defines a method with the same name as one in its parent, so the child's version is used for child objs. No special keyword is needed java's @Override is optional there, and python has nothing like it just reuse the name.
Python checks the obj's own class first, then moves up the parent chain and stops st the first match thats why the child's version wins. The parent's version is not deleted parent's object still use it and the child can call it with super().
Python ignores the signature only the name matters. So the parameters don't have to match tho they should in good design.
Overriding **init** is also overriding and thats why you need super().**init**()

super() Keyword:

`super()` gives you access to the parent class's method from inside a child class. super().**init**() this runs the parent's constructor so the parent's attributes get set up. super().method() runs the parent's version of an overriden method then adds extra behavior.
super() is a constructor because the above mentioned supers become super().method
As said before if a child defines its own **init** the parent's does not run automatically. Without super().**init**(), the parent's attributes are never created.
in Java super() must be the first line of a constructor. In python it's not forced, but call it first as a habit so parent attributes exist before you use them.
super() follows the MRO, not just "the one parent". This matter with multiple inheritance.
Unlike java python's is a function call super() and the constructor call is super().**init**(...) not super(...).
While calling the parent directly is an option it is better to use super(...) because it doesn't hardcode the parent name and works with multiple inheritances.

Multiple Inheritance and MRO:

Multiple Inheritance: A class with more than one parent, java doesn't allow this for classes but python does. MRO is an order in which python searches classes when you call a method or access an attribute. The first class that has the name wins.

Basic rules in order,

1. The class itself comes first
2. Parents are checked left and right as written in the parentheses.
3. A parent always comes after all its children
4. Object is always last.

Diamond Problem: B and C both inherit from A and D inherits from B and C. Which A method does D use? Python avoids ambiguity and duplicates A apprears once in the MRO after both B and C
super() follows the MRO, not "the one parent". In a diamond, super() in B can go to C, not A. That's why every class in the chain should call super(), so each one runs exactly once.

Polymorphism:

It means many forms, the same method name or operation behaves differently depending on the object it's used on.

Python has diff ways to achieve polymorphism:

1. Through inheritance: Children override a parent's method. Same as java's runtime polymorphism.

2. Duck typing: In this method python doesn't care about an object's class, only whether it has the method you call no common parents or interface needed.

3. Built-in polymorphism: len() works on strings, lists, and dicts. '+' adds numbers and joins strings.

4. Operator polymorphism: you own classes can define what '+' means.

Java Difference: Java needs a shared class or interface for polymorphism. Python doesn't because duck typing works with any object that has the right method.

The payoff: you can write one function that works with many types and ass new types later without changing that function.

Method Overloading:

It refers to several methods with the same name but different parameters in one class the compiler picks one based on the arguments. Python supports it in a different way compared to java like if you define a method with the same name as the one already existing it will replace the definition of that method with the latest one.
This happens because python has no compile-time type checking and a name just points to one object there's no signature-based dispatch.
But if you still want the do it the java way there are a few methods to get the same effect them being,
Default arguments: def add(self, a, b=0, c=0)
\*args: accept any number of positional arguments. These collect extra positional arguments into a tuple.
\*\*kwargs: accept any number of keyword arguments. These collect extra keywords arguments into a dict.
Type checks with isinstance inside one method
These are a few methods you can use to get the same effect as java method overloading.

Abstraction:

It means showing what an object does and hiding how it does it. The user needs to know the interface, not the internals. For example when we press the accelerator in a car it burns fuel and pushes the car forward but we don't know what processes take place inside the engine but we do know that it will push the car forward we use car.drive().

Abstraction vs Encapsulation:

Abstraction is about design it hides complexity and exposes only simple interface. Encapsulation on the other hand is about protecting it bundles data and methods and controlling access to the data.
There are two ways in python to achieve abstraction
send_mail() its a simple method that hides the details and the other is abstract classes these are classes that define what methods must exist but leaves the how to its children. This is the formal tool it uses the adc module.
Java uses abstract classes and interface, python has no interface keyword so abstract classes from adc do both jobs.
Abstraction is not enforced just by writing a normal class. it only becomes enforced with abstract classes
Abstraction in python is achieved from abstract classes and abstract methods from adc module.

Abstract Classes and Abstract methods:

Abstract methods are declared in a parent class but has no real implementation children must implement it. An abstract class is a class that has at least one abstract method. it's a template and you cannot create an object from it. In order to use these methods you need abc module you can import abc module and make a class inherit from ABC and then mark them with `@abstractmethod`
If the children do not implement every abstract method the child is also abstract ans creating it raises 'TypeError'. An abstract class fails at object creation which is much earlier. An abstract class can also have normal methods with **init**, attributes and ready-made behavior that children reuse.
Unlike python has no interface keyword, so an abstract class with only abstract methods is python's interface. Those methods can still have a busy even if its just pass, children can call it with super(), though that is rare.

Dunder/Magic methods:

Dunder = double underscore they are also called magic methods as in they are special methods named like `__init__` or `__str__`. Python calls them automatically when you use a certain syntax or built-in function on ur obj. You can never call them directly you write len(x) python call `x.__len__()` you write 'a + b' python calls `a.__add__(b)` the mist commonly used one is `__init__` to create an object. These methods define and teach python how ur object should behavewith built-ins like print(), len(), ==, +, [] and for.

Java comparison: `__str__` is like isString(), `__len__` is like sie() .etc..

The most important ones:

`__init__` = Book(...) == Initialize the object
`__str__` = print(obj), str(obj) == Readable text for user
`__repr__` = repr(obj), shown in lists and the shell == Unambiguous text for devs
`__len__` = len(obj) == size of the object
`__eq__` = a == b == define when two objects are equal
`__lt__` = a < b (also used by sort) == define ordering
`__getitem__` = obj[0] == indexing
`__contain__` = x in obj == Membership test
`__iter__` = for x in obj == Make the object loopable
`__call__` = obj() == Make the object callable like a function
`__del__` = object is destroyed == Cleanup(rarely needed)

Operator Overloading:

Operator overloading means defining what operators like "+, -, \*, ==, <, >" do for you own objects, it works through the dunder methods. Java does not allow operator overloading the sole exception being '+' for strings. Where as python does which is why Vector(1, 2) + Vector(3, 4) works here.
The method should usually return a new object and leave the originals unchanged. It will return 'NotImplemented' if the operand is a type it doesn't support. Python then tries other options or raises a clean 'TypeError'.
This is to be used only when the operator's meaning is obvious like adding two vector's makes sense adding two students's doesn't.

Common operator methods:

- == `__add__`

* == `__sub__`

- == `__mul__`
  / == `__truediv__`
  // == `__floordiv__`
  % == `__mod__`
  \*\* == `__pow__`
  += == `__iadd__`
  == == `__eq__`
  != == `__ne__`
  < == `__lt__`
  <= == `__le__`
  > == `__gt__`
  > = == `__ge__`
  > -x == `__neg__`
  > abs(x) == `__abs__`

NotImplemented and NotImplementedError are not same NotImplemented is a value returned from operator methods to say "i don't support this operand type try something else" where as NotImplementedError is an exception raised in methods that children are supposed to override.

Composition:

It means building a class by putting other objects inside it it models a 'has-a' relationship like a car has an engine just like how inheritance is a 'is-a' class.
In composition the part is owned by the whole the container creates its parts usually inside `__init__`. When the container is destroyed, the parts go with it.
The outer class delegates work to the inner objs like car.start() it then calls self.engine.start().
In java also its the same its a field that holds another obj created inside the constructor. Inheritance is generally used so that we can reuse the code and when it doesn't satisfy the 'is-a' test we can use composition instead.
