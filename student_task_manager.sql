create database students_task_manager;

use students_task_manager;

create table student 
(
student_id int primary key auto_increment,
First_name varchar(100),
Last_name varchar(100),
Gender varchar(20),
Mobile_number varchar(20),
Email varchar(100),
Course_name varchar(100),
Adimission_date date
);

insert into student 
(
First_name,
Last_name,
Gender,
Mobile_number,
Email,
Course_name,
Adimission_date
)

values
(
'Nemo',
'Patil',
'Female',
'8208952090',
'nemopatil25@test.com',
'Python',
curdate()
);

select * from student;

insert into student 
(
First_name,
Last_name,
Gender,
Mobile_number,
Email,
Course_name,
Adimission_date
)

values
(
'Savi',
'Patil',
'Female',
'8208952067',
'savipatil17@test.com',
'C#',
curdate()
);

select * from student;

describe student;

create table attendance
(
 attendance_id int primary key auto_increment,
 student_id int ,
 attendance_date date, 
 attendance_status varchar(20),
 remarks text,
 foreign key (student_id)
 references student(student_id)
 );
  
create table tasks
(
  task_id int primary key auto_increment,
  task_name varchar(100) not null,
  due_date date,
  maximum_marks int not null default 100
  );

 
describe tasks;



alter table tasks 
add column task_description text;

select * from tasks;

create table student_tasks
(
 student_task_id int primary key auto_increment,
 student_id int ,
 task_id int, 
 marks_obtained int,
 submission_date date,
 submission_status varchar(50),
 remarks text,
 foreign key (student_id)
 references student(student_id),
 foreign key (task_id)
 references tasks(task_id)
 );




