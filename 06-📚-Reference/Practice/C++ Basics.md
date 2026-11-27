---
title: "C++ Basics"
type: concept
tags: [cpp, practice]
source: "IoT/C++"
status: done
created: 2026-11-03
difficulty: beginner
date: 2026-11-05
cssclasses: [lab-note]
---

# C++ Basics

> [!abstract] Summary
> My C++ practice is 12 small files in `IoT/C++`, written from 31 March to 7 April 2026. They cover `cin` and `cout`, strings, the ternary operator, the range-based `for`, structures, pointers, classes, constructors, inheritance, templates and lambdas.
> Arduino sketches are C++, so the same ideas appear in my ESP32 code, for example `Stepper stepper(...)` and `Serial.begin()`.

## How it works

C++ started as "C with classes". Most C code also compiles as C++. On top of C, my files use:

- **classes**: a struct that also holds functions (methods), with `private` and `public` parts;
- **constructors**: a function that runs by itself when an object is created;
- **inheritance**: a new class that reuses the parts of an old one;
- **`std::string`** and streams (`cin`, `cout`) instead of `char` arrays and `printf()`;
- **templates** and **lambdas**: one function for many types, and small functions without a name.

The three inheritance shapes in `inheritance.cpp` (the arrow points from the base class to the class that inherits from it):

```mermaid
flowchart TB
    subgraph single["Single"]
        F1["Father"] --> S1["Son"]
    end
    subgraph multiple["Multiple"]
        F2["Father"] --> S2["Son"]
        M2["Mother"] --> S2
    end
    subgraph multilevel["Multi-level"]
        G3["GrandFather"] --> M3["Mother"] --> S3["Son"]
    end
```

## Input and output: cin and cout

`IoT/C++/dataType.cpp`

```cpp
#include<iostream>
using namespace std;
int main(){
    int a,b,c;
    cin>>a>>b;
    c=a+b;
    cout<<c;
}
```

- `#include<iostream>` brings in `cin` and `cout`.
- `using namespace std;` lets me write `cout` instead of `std::cout`.
- `cin>>a>>b;` reads two numbers from the keyboard. `>>` is the extraction operator: it takes data out of the input stream.
- `cout<<c;` prints the sum. `<<` is the insertion operator: it puts data into the output stream.
- The file name says "dataType", but the program adds two numbers.

`hello.cpp` has the same addition with a prompt, plus a namespace example (both inside `/* */` comments in the file):

```cpp
namespace name
{
    string n="Hello";
}
int main()
{
    cout<<name::n<<endl;
}
```

A namespace is a named group of names. `name::n` picks `n` from the group `name`, just as `std::cout` picks `cout` from `std`. `endl` ends the line and flushes the output.

## Conditions: the ternary operator

`IoT/C++/if.cpp` (`math.cpp` holds the same code)

```cpp
    int time = 20;
string result = (time == 20) ? "true" : "false";
cout << result;
```

`condition ? a : b` gives `a` when the condition is true and `b` when it is false. It is a short `if`/`else` that returns a value. This program prints `true`.

## Strings

`IoT/C++/string.cpp` (the string lines are comments in the file)

```cpp
string fname="abcsldvnmlsvd";
string lname="def";
//string name=fname+lname; add string
//cout<<name;
//cout<<fname.length(); find the lenth of string
//cout<<fname[0]; print one letter in string
//string a;  //get str input
//cin>>a;
//cout<<a;
```

More string methods from `hello.cpp`:

```cpp
    string a="hello";
    cout<<a<<endl;
    a.push_back('H');
    cout<<a<<endl;
    a.pop_back();
    cout<<a<<endl;
     a.pop_back();
    cout<<a<<endl;
```

This prints `hello`, `helloH`, `hello` and `hell`.

| C++ code | What it does | The C way (see [[Strings in C]]) |
|---|---|---|
| `fname + lname` | joins two strings | `strcat()` into a buffer that is big enough |
| `fname.length()` | number of characters | `strlen()` |
| `fname[0]` | the first character | the same |
| `a.push_back('H')` | adds one character at the end | write the character, then a new `'\0'` |
| `a.pop_back()` | removes the last character | move the `'\0'` one place back |
| `a.swap(b)` | swaps two strings (in `hello.cpp`: `gi hi` becomes `hi gi`) | three `strcpy()` calls |
| `cin>>a` | reads one word, up to a space | `scanf("%s", a)` |

A `std::string` grows by itself, because it takes memory from the heap (dynamic memory). Small microcontrollers have little RAM, so many embedded projects avoid that and use fixed `char` arrays.

`hello.cpp` also walks through a string with iterators:

```cpp
    string a="Ramkumar";
    string::iterator it;
    for(it=a.begin(); it!=a.end(); it++)
    {
        cout<<*it<<endl;
    }
    cout<<"----"<<endl;
    string::reverse_iterator it1;
    for(it1=a.rbegin(); it1!=a.rend(); it1++)
    {
        cout<<*it1<<endl;
    }
```

An iterator works like a pointer into the string. `begin()` points at the first character and `end()` points one place after the last. `*it` reads the character. `rbegin()` and `rend()` walk backwards, so the second loop prints `ramukmaR`, one letter per line.

## The range-based for loop

`IoT/C++/for each.cpp` (commented-out array version removed)

```cpp
    string name="sethu";
    for(char a : name){
        cout<<a<<endl;
    }
```

`for (char a : name)` visits every character of `name`: `s`, `e`, `t`, `h`, `u`, one per line. There is no index, so the loop cannot run past the end.

The same loop over an array in `hello.cpp`:

```cpp
    char a[5]={65,66,67,68,69};
    for(auto x: a)
    {
        cout<<x<<endl;
    }
```

`auto` lets the compiler choose the type, here `char`. 65 is the ASCII code of `A`, so this prints `A` to `E`.

## Structures

`IoT/C++/all.cpp`

```cpp
struct{
    int num;
    string name;
}info[10];
int main(){
info[0].num=10;
info[0].name="abc";
info[1].num=20;
info[1].name="askmvlfkbmbc";
cout<<info[1].name<<endl;
cout<<info[1].num<<endl;
}
```

- The struct has no type name (an anonymous struct). `info[10]` declares an array of 10 of them in the same line.
- `info[1].name` uses the dot operator to reach one member.
- `info` is a global, so the 8 unused elements start as 0 and empty strings.
- The program prints `askmvlfkbmbc` and `20`.

A C++ struct can hold a `string`, and even functions. More in [[Structures]].

## Pointers

`IoT/C++/pointer.cpp` (first block, inside a `/* */` comment)

```cpp
int a=10;
cout<<a<<endl;
int *p=&a;
cout<<p<<endl;
cout<<&a<<endl;
```

`&a` is the address of `a`. `int *p` stores that address. `cout<<p` and `cout<<&a` print the same address in hex, and `*p` would read the value 10. More in [[Pointers in C - Embedded]].

## Classes and objects

`IoT/C++/Class&Objects.cpp`

```cpp
class A
{
private:
    int age;
    string name;
public:
    void getdata()
    {
        cout<<"Enter The name And Name:"<<endl;
        cin>>name>>age;
    }
    void get(string n,int a)
    {
        name=n;
        age=a;
    }
    string add(){
        return name + to_string(age);
    }
    int str_count(string s){
        return s.length();
    }
    void display()
    {
        cout<<"Name="<<name<<endl;
        cout<<"Age:"<<age<<endl;
        string combined = add();
        int total = str_count(combined);
        cout<<"Name+Age="<<combined<<endl;
        cout<<"Total Number is:"<<total<<endl;
        }
};
int main()
{
    A one;
    one.getdata();
    one.display();
    A d;
    d.get("hi",9);
    d.display();
}
```

- A class is a type that keeps data (members) and functions (methods) together.
- `private:` members can be used only inside the class. `public:` methods can be called from `main()`. So `one.age = 5;` would not compile, and `main()` must use `getdata()` or `get()`. Hiding the data like this is called encapsulation.
- `A one;` creates an object, and `one.getdata()` calls a method on it.
- `to_string(age)` turns the number into text, so `add()` can join it to the name. `str_count()` returns the number of characters.

Output for the input `Ravi 20`:

```text
Enter The name And Name:
Name=Ravi
Age:20
Name+Age=Ravi20
Total Number is:6
Name=hi
Age:9
Name+Age=hi9
Total Number is:3
```

The second block of `pointer.cpp` has the same class with `public` data, so there `main()` writes `one.name="Ram";` directly.

## Constructors

`IoT/C++/constructor.cpp` (first block, inside a `/* */` comment)

```cpp
class A
{
    private:
    int length,breadth;
    public:
     A()
    {
        length=2;
        breadth=1;
    }
    A(int l,int b)
    {
        length=l;
        breadth=b;
    }
    A(A &x)
    {
        length=x.length;
        breadth=x.breadth;
    }
    void display()
    {
        cout<<length*breadth<<endl;
    }
};
int main() {
  A one(7,8); //parametric constructor
  A two;      //default constructor
  A three(one);//copy constructor
  one.display();
  two.display();
  three.display();
}
```

- A constructor has the class name and no return type. It runs by itself when an object is created.
- The class has three constructors with different parameters. This is called overloading, and the compiler picks one by the arguments.
- A copy constructor usually takes `const A &x`, so it can also copy a constant object.

| Object | Constructor that runs | `display()` prints |
|---|---|---|
| `A one(7,8)` | `A(int l,int b)` | 7 x 8 = 56 |
| `A two` | `A()` | 2 x 1 = 2 |
| `A three(one)` | `A(A &x)`, a copy of `one` | 56 |

The second block uses a member initializer list:

```cpp
    A(int l,int B,int h):a(l),b(B),c(h){ }
```

`:a(l),b(B),c(h)` sets the members before the constructor body runs. With `A one(7,8,9);` its `display()` prints `789`, because there are no spaces between the numbers.

## Inheritance

`IoT/C++/inheritance.cpp` (four blocks, all inside `/* */` comments)

```cpp
class Father
{
public:
    void display()
    {
        cout<<"i own 3bhk house"<<endl;
    }
};
class Son:public Father
{
public:
    void display1()
    {
        cout<<"i own Audi car"<<endl;
    }
};
```

`class Son:public Father` means a `Son` object also has everything that is public in `Father`. So `s1.display()` works on a `Son`.

| Block | Classes | What it shows |
|---|---|---|
| single | Father → Son | one base class |
| multiple | Father and Mother → Son | two base classes at once |
| multi-level | GrandFather → Mother → Son | a chain of classes |
| protected | A → B | a `protected` member can be used inside the child class, but not from `main()` |

The protected block:

```cpp
class A
{
protected:
    int a;
};
class B:public A
{
public:
    void display()
    {
        a=10;
        cout<<a<<endl;
    }
};
int main()
{
    B one;
   // one.a=10;
    one.display();
}
```

`// one.a=10;` is commented out because it would not compile: `main()` cannot reach a protected member.

## Templates and lambdas

The template in `hello.cpp`:

```cpp
template<class T>
void swapping(T &a,T &b)
{
    T temp;
    temp=a;
    a=b;
    b=temp;
     cout<<a<<" "<<b<<endl;
}
```

- `template<class T>` makes one function for any type `T`. In `main()`, `swapping()` works with two `int`s (`20 10`) and with two `string`s (`sam Ram`). The compiler makes one copy of the function for each type.
- `T &a` is a reference: `a` is another name for the caller's variable, so the swap changes the caller's values. In C I would pass pointers (`int *a`).

The lambda in `IoT/C++/text.cpp` (the commented-out function above it is removed):

```cpp
using namespace std;
int main(){
auto add[]=(auto a , auto b){
    return a+b;
};
cout<<add(10,20);
}
```

A lambda is a function without a name, written inside another function. The square brackets `[]` start the lambda, so they come right after `=` and before the parameter list. The file has them in the wrong place, so it does not compile (see [[C++ Basics#Common mistakes]]).

## Key syntax: C and C++ side by side

| Job | C | C++ |
|---|---|---|
| print | `printf("%d\n", c);` | `cout << c << endl;` |
| read | `scanf("%d %d", &a, &b);` | `cin >> a >> b;` |
| text | `char s[20]; strcpy(s, "abc");` | `string s = "abc";` |
| length | `strlen(s)` | `s.length()` |
| loop over an array | `for (i = 0; i < 5; i++)` | `for (auto x : a)` |
| group data | `struct` with data only | `struct` or `class` with data and functions |
| change the caller's variable | `void f(int *p)` | `void f(int &r)` |
| one function for many types | a macro or a copy per type | `template<class T>` |

## In my projects

| Board | Note | Where C++ shows up |
|---|---|---|
| ESP32 | [[ESP32 - Overview and Projects]] | `Stepper stepper(stepsPerRevolution, IN1, IN3, IN2, IN4);` creates an object and calls its constructor. `stepper.step()` calls a method. `Serial` and `WiFi` are ready-made objects. |

My practice files, with the result of building each one with `g++ -std=c++17`:

| File | Topic | Builds and runs? |
|---|---|---|
| `hello.cpp` | hello world, namespace, `cin`/`cout`, `push_back`/`pop_back`, template, iterators, range-based `for`, `swap` | no: every block is commented out, so there is no `main()` |
| `dataType.cpp` | read two numbers and add them | yes |
| `if.cpp` | the ternary operator | yes, prints `true` |
| `math.cpp` | the same code as `if.cpp` | yes |
| `string.cpp` | string join, length, index and input | yes, but it prints nothing (the string lines are comments) |
| `for each.cpp` | range-based `for` over a string | yes |
| `all.cpp` | an array of anonymous structs | yes |
| `text.cpp` | a function (commented out), then a lambda | no: compile error in the lambda |
| `pointer.cpp` | a pointer, then classes | no: `class A` is defined twice |
| `Class&Objects.cpp` | a class with private data and methods | yes |
| `constructor.cpp` | default, parameterized and copy constructors, initializer list | no: all commented out, no `main()` |
| `inheritance.cpp` | single, multiple, multi-level, protected | no: all commented out, no `main()` |

The `.exe` and `.o` files next to the sources are Windows builds from the same days. Some are older than the last edit of their source, so they do not match the code today. For example, `text.exe` is from 15:27 and `text.cpp` was saved at 15:42.

## Common mistakes

> [!bug] pointer.cpp: the same class twice
> The file defines `class A` two times, one after the other. g++ stops with `error: redefinition of 'class A'`. Delete the second copy. The program then works like `Class&Objects.cpp`, without `add()` and `str_count()`.

> [!bug] text.cpp: the lambda brackets are in the wrong place
> `auto add[]=(auto a , auto b){` gives `error: expected primary-expression before 'auto'`. The brackets `[]` start the lambda, so they come after `=`:
> ```cpp
> auto add = [](auto a, auto b){
>     return a+b;
> };
> ```
> With this change the program prints `30`. `auto` parameters in a lambda need C++14 or newer.

> [!bug] hello.cpp, constructor.cpp and inheritance.cpp have no main()
> Every block is inside `/* */`, so the linker reports `undefined reference to 'main'`. To run one example, remove the comment marks around one block only. Each block has its own `main()`, and some blocks reuse the same class names.

> [!bug] hello.cpp: the operator names are swapped
> The comments call `<<` "exsertion" and `>>` "insertion". It is the other way round: `<<` is the insertion operator (it puts data into `cout`), and `>>` is the extraction operator (it takes data out of `cin`).

> [!bug] Class&Objects.cpp: wrong prompt text
> `"Enter The name And Name:"` asks for the name twice. The program reads a name and then an age, so write `"Enter the name and age:"`.

> [!tip] Include what you use
> Several files, for example `all.cpp`, `string.cpp` and `Class&Objects.cpp`, use `string` and `to_string()` without `#include<string>`. g++ brings it in through `<iostream>`, but the C++ standard does not promise that, and another compiler can fail. Add `#include<string>`.

> [!tip] File names that do not match the code
> `dataType.cpp` adds two numbers, `math.cpp` is a copy of `if.cpp`, and `all.cpp` is about structs. Names such as `add_numbers.cpp`, `ternary.cpp` and `struct_array.cpp` make the folder easier to search.

## Self-test questions

> [!question]- What is the difference between a struct and a class in C++?
> Only the default access. Members of a `struct` are public by default, and members of a `class` are private by default. Both can have methods, constructors and inheritance.

> [!question]- What is a constructor, and when does a copy constructor run?
> A constructor is a method with the class name and no return type. It runs by itself when an object is created. The copy constructor runs when a new object is made from an existing one, for example `A three(one);`, or when an object is passed or returned by value.

> [!question]- What is the difference between a pointer and a reference?
> A pointer holds an address. It can be null, it can point somewhere else later, and you read the value with `*p`. A reference is another name for an existing variable. It must be set when it is created, it cannot be moved to another variable, and it needs no `*`.

> [!question]- What do private, protected and public mean?
> `private`: only the class itself can use the member. `protected`: the class and the classes that inherit from it. `public`: any code.

> [!question]- Why do many embedded projects avoid std::string and new?
> Both take memory from the heap at run time. With little RAM the heap can break into small free pieces (fragmentation), and an allocation can fail long after the start. Fixed buffers make the memory use known at compile time.

> [!question]- What does a template cost?
> Nothing at run time. The compiler makes a separate copy of the code for each type that is used, so each extra type adds program size.

## Key Takeaways

- My C++ practice is 12 small files in `IoT/C++`, written from 31 March to 7 April 2026.
- Arduino sketches are C++, so the same ideas appear in my ESP32 code, for example `Stepper stepper(...)` and `Serial.begin()`.

## Related

- [[1.C Topics]], [[Structures]], [[Pointers in C - Embedded]]
- [[Strings in C]], [[Arrays in C]], [[1.5.Functions in C]], [[1.3.Operators]], [[1.4.Control Flow]]
- [[Header Files and Modular Code]], [[Compilation Process]]
- [[ESP32 - Overview and Projects]], [[C Practice - Day by Day]], [[Python Course]]
