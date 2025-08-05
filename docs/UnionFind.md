# UnionFind

## 概要
UnionFind(またはDisjoint Set Union, DSU)は、素集合データ構造で、要素の属する集合を管理するのに使われます。主に**グループ分け**や**連結成分の判定**に使われます。

## メソッド解説
| メソッド名 | 説明 | 
| --- | --- |
| __init__(n) | 要素数`n`のUnionFindを初期化します。 | 
| find(x) | 要素`x`の属するグループの代表を返します。 | 
| union(x, y) | 要素`x`と`y`が属するグループを統合します。 |
| size(x) | 要素`x`が属するグループの要素数を返します。 |
| same(x, y) | 要素`x`と`y`が同じグループに属するかを判定します。 |
| members(x) | 要素`x`が属するグループに含まれる全要素を返します。 |
| roots() | すべてのグループの代表要素を返します。 |
| group_count() | 現在存在するグループの個数を返します。 |

## 使用例
``` Python
uf = UnionFind(10)

uf.union(1, 2)
uf.union(3, 4)
uf.union(2, 4)

print(uf.same(1, 3))     # True
print(uf.members(1))     # [1, 2, 3, 4]
print(uf.size(1))        # 4
print(uf.roots())        # [0, 1, 5, 6, 7, 8, 9]
print(uf.group_count())  # 7
```