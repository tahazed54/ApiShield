import fastapi as fa
import pydantic as pd
import sqlite3 as sq

#connection avec base de donnee



#creér un objet FAstAPI
app=fa.FastAPI()

class NoteCl(pd.BaseModel):
    titre: str
    contenue: str

@app.get("/health")
def route1():
    return {"type":"test","result":"first get api obtained"}



@app.get("/notes/{note_id}")
def chercher(note_id: int):
    con=sq.connect("Notes.bd")
    cur=con.cursor()
    res=cur.execute("select id from notes where id="+str(note_id))
    if (note_id,) in res.fetchall():
        res=cur.execute("select * from notes where id="+str(note_id)).fetchone()
        note={"title":res[1],"contenue":res[2]}
        con.close()
        return note
    con.close()
    return {"erreur":"note inexistant"}


@app.post("/creat_note/{note_id}")
def ajout(note_id: int,titre: str=None , contenue: str=None ):
    con=sq.connect("Notes.bd")
    cur=con.cursor()
    res=cur.execute("select id from notes where id="+str(note_id))
    if (note_id,) in res.fetchall():
        con.close()
        return {"erreur":"note existé"}
    cur.execute("insert into notes values("+str(note_id)+",'"+str(titre)+"','"+str(contenue)+"')")
    con.commit()
    con.close()
    return {"result":"insert succer","id":note_id,"titre":titre,"contenue":contenue}
    
    
