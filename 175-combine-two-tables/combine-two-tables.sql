# Write your MySQL query statement below
select person.lastName , person.firstName,
address.city , address.state 
from person 
left join address 
on person.personid = address.personid;
