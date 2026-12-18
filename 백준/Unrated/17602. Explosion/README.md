# [Unrated] Explosion - 17602 

[문제 링크](https://acmicpc.net/problem/17602) 

### 성능 요약

메모리: 37552 KB, 시간: 393 ms, 언어: Python 3

### 분류

분류 없음

### 제출 일자

2026년 12월 18일 23:29:09

### 문제 설명

<p>In the Konosuba World, Megumin is a famous archwizard for her trademark Explosion magic. She must cast Explosion once a day or die. Her Explosion magic is extremely powerful and consumes a lot of energy. Megumin can only cast Explosion once a day, and she always becomes exhausted after casting Explosion. That is why her teammate Kazuma always carries her home and worries about her.</p>

<p>Today, Megumin practices her Explosion on a plain area. There are n trees on the plain, and the i-th tree is located at (x<sub>i</sub>, y<sub>i</sub>) for 1 ≤ i ≤ n. You may assume that (x<sub>i</sub>, y<sub>i</sub>) ̸= (x<sub>j</sub>, y<sub>j</sub>) for i ̸= j. Megumin wants to find a tree to stand on its top, then cast her Explosion with the longest spell in the Konosuba World. Her Explosion can destroy everything within a circular area of radius r. That is, if the area is centered at (c<sub>x</sub>, c<sub>y</sub>) and a tree is located at (x, y) where (x − c<sub>x</sub>)<sup>2</sup> + (y − c<sub>y</sub>)<sup>2</sup> ≤ r<sup>2</sup>, then the tree will disappear after Megumin’s Explosion.</p>

<p>Kazuma is trying to find an ideal way for Megumin to cast Explosion. Assume that Megumin stands on the top of the tree located at (x, y) and then casts Explosion on the circular area centered at (c<sub>x</sub>, c<sub>y</sub>). This way is ideal if it satisfies the following conditions.</p>

<ul>
<li>Megumin won’t hurt herself while casting Explosion. That is, (x − c<sub>x</sub>)<sup>2</sup> + (y − c<sub>y</sub>)<sup>2</sup> &gt; r<sup>2</sup>.</li>
<li>All the other trees must disappear after Megumin’s Explosion. That is, for any i such that (x<sub>i</sub>, y<sub>i</sub>) ̸= (x, y), we have (x<sub>i</sub> − c<sub>x</sub>)<sup>2</sup> + (y<sub>i</sub> − c<sub>y</sub>)<sup>2</sup> ≤ r<sup>2</sup>.</li>
</ul>

<p>Please help Kazuma to find out an ideal way. If there is no such way for Megumin to cast, output −1. Otherwise, please tell Kazuma where the tree for Megumin to stand and the center of Megumin’s Explosion are.</p>

### 입력 

 <p>The first line contains two integers n and r. n is the number of the trees, and r is the radius of Explosion. The following n lines describe the positions of the trees. Each of them contains two integers x and y, and the corresponding tree is located at (x, y).</p>

### 출력 

 <p>If there is no ideal way, output −1 on a line. Otherwise, output two lines. The first line contains two integers x and y separated by a blank. Megumin can safely cast Explosion on the top of the tree at (x, y). The second line contains two real numbers c<sub>x</sub> and c<sub>y</sub> separated by a blank. Megumin should cast Explosion certered at (c<sub>x</sub>, c<sub>y</sub>) to destroy all the other trees. Please note that c<sub>x</sub> and c<sub>y</sub> may be fractional numbers.</p>

