# SerialChecker

database course task. program checks if a schedule is conflict serializable or not.

prints 1 if it is, 0 if its not.

## how to run

```
python SerialChecker.py < input.txt
```

## input example

```
T
2,READ(A)
4,WRITE(B)
T
1,READ(A)
3,READ(B)
5,WRITE(B)
11,WRITE(C)
T
4,READ(C)
7,WRITE(C)
```

T means new transaction starts. then lines are time,operation.

## how it works

- reads all operations from input
- makes precedence graph. if two operations from different transactions use same item and one of them is WRITE, there is an edge from the earlier one to the later one
- if graph has a cycle its not conflict serializable

for example above output is 0 (T1 and T2 both depend on each other because of B)
