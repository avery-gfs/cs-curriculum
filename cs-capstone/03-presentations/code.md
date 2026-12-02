```ptls
names = ["Alina", "Hezekiah", "Jonathan", "Max", "Mohammad", "Ty"]

fn sayHi(name)
  punct = "!" * len(name)
  "Hello $name$punct"
end

names
  $ sayHi
  $ print
```

```py
names = ["Alina", "Hezekiah", "Jonathan", "Max", "Mohammad", "Ty"]

def say_hi(name):
    punct = "!" * len(name)
    return f"Hello {name}{punct}"

for name in names:
    print(say_hi(name))
```

```clj
(def names ["Alina" "Hezekiah" "Jonathan" "Max" "Mohammad" "Ty"])

(defn say-hi [name]
  (let [punct (apply str (repeat (count name) "!"))]
    (str "Hello " name punct)))

(doseq [name names]
  (println (say-hi name)))
```

```rs
fn say_hi(name: &str) -> String {
    let punct = "!".repeat(name.chars().count());
    format!("Hello {name}{punct}")
}

fn main() {
    let names = ["Alina", "Hezekiah", "Jonathan", "Max", "Mohammad", "Ty"];

    names
        .into_iter()
        .map(say_hi)
        .for_each(|greeting| println!("{greeting}"));
}
```

```c
#include <stdio.h>
#include <string.h>

void say_hi(const char *name, char *greeting) {
    strcpy(greeting, "Hello ");
    strcat(greeting, name);

    for (int i = 0; i < strlen(name); i++) {
        strcat(greeting, "!");
    }
}

int main(void) {
    const char *names[] = {"Alina", "Hezekiah", "Jonathan", "Max", "Mohammad", "Ty"};
    char greeting[64];

    for (int i = 0; i < 5; i++) {
        say_hi(names[i], greeting);
        puts(greeting);
    }

    return 0;
}
```

```hs
names = ["Alina", "Hezekiah", "Jonathan", "Max", "Mohammad", "Ty"]

punct :: String
punct = repeat '!'

sayHi :: String -> String
sayHi name = "Hello " ++ name ++ take (length name) punct

main :: IO ()
main = mapM_ (putStrLn . sayHi) names
```

```apl
names ← 'Alina' 'Hezekiah' 'Jonathan' 'Max' 'Mohammad' 'Ty'

SayHi ← {'Hello ',⍵,(≢⍵)⍴'!'}

⎕ ← ↑ SayHi¨ names
```
