 

SELECT * from users
INNER JOIN cep_info ON users.cep = cep_info.cep;