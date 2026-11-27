| Request | Content | Cache behavior |
|---|---|---|
| Request 1 | System<br>+ User(1) + Asst(1)<br>+ **User(2)** ◀ cache | Everything written to cache |
| Request 2 | System<br>+ User(1) + Asst(1)<br>+ User(2) + Asst(2)<br>+ **User(3)** ◀ cache | System through User(2) read from cache;<br>Asst(2) + User(3) written to cache |
| Request 3 | System<br>+ User(1) + Asst(1)<br>+ User(2) + Asst(2)<br>+ User(3) + Asst(3)<br>+ **User(4)** ◀ cache | System through User(3) read from cache;<br>Asst(3) + User(4) written to cache |
