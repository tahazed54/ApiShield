# relier à la base de donnée
## Notes.bd :
	notes(
		  id		int		primary key,
		  titre		varchar(30),
		  contenue	varchar(500)
		  )
		  
## notes :
	(1,"first insert","please work this time")
	

	
# relier à la API
## /health 
	type: GET REQUET
	api simple qui retourner un JSON simple


## /notes/{note-id} :
	type: GET REQUET
	****************************
	--path parametre---
	note_id: entier
	****************************
	---functionnemant---
	retourner un JSON :de forme:	cas succes=> {"titre":titre-de-note,"contenue":contenue-de-note}
									cas echec=> {"erreur":"note inexistant"}	 
## /creat_note/{note-id}
	type: POST REQUET
	****************************
	-----path parametre----
	note_id: entier
	****************************
	-----query paramatre---
	_titre_: chaine
	_contenue_: chaine
	****************************
	---functionnemant---
	ajouter (s'il non exist) un note avec id {note-id} et titre=_titre_ et contenue=_contenue_
	retourner un JSON de la forme: cas succes =>{"result": "insert succer","id": note-id,"titre":_titre_,"contenue":_contenue_}
								   cas d'erreur =>{"erreur":"note existé"}





