# A free row in a sum-dominant set

**Question.** In [Nathanson, Problem 7, p. 136](https://www.theoryofnumbers.com/melnathanson/pdfs/nath2017-169.pdf#page=14), the cardinality must be fixed before constructing infinitely many affine classes. The earlier theorem in the paper supplies infinitely many cardinalities. Here is a uniform construction.

**Theorem.** For each integer $k\ge32$ there are infinitely many pairwise affinely inequivalent integer sets $X$ of size $k$ with $|X+X|>|X-X|$.

**Proof.** Write $k=8m+s$ with $0\le s<8$. Use the classical eight-point example
$$A=\{0,2,3,4,7,11,12,14\}.$$
Adding each element to the elements at least as large gives the following rows.
~~~text
0    0  2  3  4  7 11 12 14
2    4  5  6  9 13 14 16
3    6  7 10 14 15 17
4    8 11 15 16 18
7   14 18 19 21
11  22 23 25
12  24 26
14  28
~~~
Thus the missing sums in $[0,28]$ are $1,20,27$. The positive differences from zero are $2,3,4,7,11,12,14$. Differences from 2 add $1,5,9,10$, and those from 3 add $8$. Neither 6 nor 13 occurs, by testing $A$ against its translates. The counts are 26 and 25.

Use integer intervals and put $J=[0,m]\setminus\{2\}$. Then
$$J+J=[0,2]\cup[3,m+1]\cup[6,2m]=[0,2m].$$
This holds already at $m=4$. Also $J-J=[-m,m]$ since subtracting 0 supplies every nonnegative difference except 2, supplied by $3-1$.

Choose any $C\subseteq A$ of size $s$. For every integer $q>28$ set
$$X_q=(A+qJ)\cup(C+2q).$$
The rows are disjoint, so $|X_q|=8m+s$. Even without the partial row, every possible vertical index of a sum or difference of the full rectangle occurs, with the full horizontal support. Inserting the partial row can therefore change neither support. Each horizontal support has diameter 28, giving
$$|X_q+X_q|=26(2m+1),\qquad |X_q-X_q|=25(2m+1).$$
Finally the minimum positive distance in each $X_q$ is 1, witnessed by 2 and 3. An affine bijection scales that minimum by the absolute slope. Its absolute slope here must be 1, so it preserves the diameter $mq+14$. This forces equal parameters. $\square$

**Checks and scope.** Negative slopes are included. No assumption that $C$ contains either endpoint is used. Taking $s=0$ leaves all the support identities intact. Spacing 28 would merge boundary sums, so the strict spacing matters. This gives at least $\max(0,\lfloor(n-14)/m\rfloor-28)$ classes in $[0,n]$. It does not determine the least size with infinitely many classes.

**Prior work.** [Hegarty, 2007](https://www.impan.pl/shop/en/publication/transaction/download/product/83466) discusses base expansion, repeated translates and deleting elements. The seed and product principle are known. The point to compare with prior work is a redundant row allowing all remainders at a fixed cardinality. See also the [journal record](https://nwejm.univ-lille.fr/index.php/nwejm/article/view/56) and [later large-family work](https://arxiv.org/abs/2611.23338). Counts of subsets with varying sizes in growing intervals alone do not settle the stated quantifier.
