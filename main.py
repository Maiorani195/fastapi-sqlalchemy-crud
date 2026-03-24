from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session 
from typing import List 
import models#modelos que acabamos de criar no arquivo anterior 
import schemas#schemas que montamos no arquivo anterior
from database import SessionLocal, engine # o que criamos no database.py
#CRIA AS TABELAS NO POSTGREESSQL CASO ELE NAO EXITE
models.Base.metadata.create_all(bind=engine)

app = FastAPI()

def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()

# definindo a funçao quechama create student e ela recebe dois parametros o primeiro o studante que vamos criar e ele vai ser validado pelo estudante create o segundo e o banco de dados que vamos criar e no caso estamos abrindo uma sessao atraves do get_db
#post é enviar uma requisiçao de prenchimento ou busca de algo, enviando uma informaçaop ao navegador
@app.post(
        '/estudantes/',
         response_model= schemas.EstudanteResponse)
def create_student (student: schemas.EstudanteCreate
                    ,db:Session=Depends(get_db)): 
        db_student = models.Estudante(**student.model_dump())
        db.add(db_student)#ESTAMOS ADICIONANDO O DB STUDENT NO BANCO DE DADOS
        db.commit()#$ESTAMOS SALVANDO ESSA ALTERAÇAO
        db.refresh(db_student) #ESTAMOS ATUALIZANDO O BANCO DE DADOS
        return db_student#ESTAMOS RETORNANDO O DB_STUDENT
    
#funçao para ler o que salvamos no banco de dados
#funçao so vai receber requirimentos get 
#o get é uma requisiçao é de entrar em algo)
@app.get('/estudantes/', response_model = List[schemas.EstudanteResponse]) 
#o tipo de resposta que vai ser validado pelo pydantic vai trazer uma lista de informaçoes
def read_student(db: Session=Depends(get_db)): 
     students = db.query(models.Estudante).all() #o sql alchemy faz a traduçao do acessar tudo , no caso seria desse jeito o select * From pasta
     return students

@app.get('/estudantes/',response_model=List[schemas.EstudanteResponse])#AQUI ESTAMOS CRIANDO O ENDPOINT
def read_student(db:Session=Depends(get_db)):#CRIAMOS A DEF QUE VAI RODAR NO BANCO 
     students =db.query(models.Estudante).all()# VAI SELECIONAR TUDO DO BANCO

@app.get("/estudantes/{estudante_id}", response_model=schemas.EstudanteResponse)# PUXA O ESTUDANTE RESPONSE QUE TEM SÓ O ID ,PEGA O ENDPOINT DE ANTES.
def ler_estudante_por_id(estudante_id: int, db: Session = Depends(get_db)):#SE A PESSOA PESQUISAR SER SER UM INT NAO VAI FUNCIONAR , PORUE SO FUNCIONA COM O ENDPOINT DE CIMA E COMM UM INT, O DB:SESSION É PARA AJUDAR AO CODIGO CHEGAR NO BANCO
     #O DEPENDS É UMA CONDIÇAO DE DEPENDENCIA , OU SEJA  A FUNÇAO SO VAI FUNCIONAR SE GET DB FUNCIONAR PRIMEIRO
     estudante = db.query(models.Estudante).filter(models.Estudante.id == estudante_id).first()#AQUI ESTAMOS SELECIONANDO OS ESTUDANTES POR ID 

     if estudante is None:# SE NAO APARECER NENHUM ID OU O ID FOR ERRADO 
          raise HTTPException(status_code=404, detail="estudante nao encontrado")# RETORNA ESSA MENSAGEM A PESSOA
     
     return estudante