"""Bounded concurrency experiment on temporary SQLite, not production D1."""
import sqlite3,tempfile,concurrent.futures,pathlib
with tempfile.TemporaryDirectory() as tmp:
 p=pathlib.Path(tmp)/'quota.db';c=sqlite3.connect(p);c.executescript((pathlib.Path(__file__).resolve().parents[1]/'schema.sql').read_text());c.close()
 query='INSERT INTO quota(day, used) VALUES (?,1) ON CONFLICT(day) DO UPDATE SET used=used+1 WHERE used < ? RETURNING used'
 def reserve(_):
  with sqlite3.connect(p,timeout=5) as conn:
   row=conn.execute(query,('2026-12-28',10)).fetchone()
   return row[0] if row else None
 with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:results=list(pool.map(reserve,range(40)))
 assert sorted(x for x in results if x is not None)==list(range(1,11))
 print('Concurrent local SQLite reservations: 40 attempts, exactly 10 accepted, 30 denied; production D1 not load-tested.')
