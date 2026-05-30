create database Sales_Analysis;
use sales_analysis;
select * from cleaned_data limit 5;



# Total revenue.

select sum(sales) as total_revenue from cleaned_data;



#sales by category.

select category, sum(sales) as sales_cat from cleaned_data 
group by category order by sales_cat desc;




#total profit.

select sum(profit) as ttl_profit from cleaned_data;




describe cleaned_data;
alter table cleaned_data modify column `order date` date;           #changed the data type to date format





ALTER TABLE cleaned_data
MODIFY COLUMN `order date` date;





#Monthly revenue trend

select date_format(`order date`,'%y-%m') as month,sum(sales) as monthly_sales 
from cleaned_data group by month 
order by monthly_sales 
desc limit 4;





#Region wise sales.

select region, sum(sales) as region_sale from cleaned_data 
group by region 
order by region_sale desc;





#Top selling product.

select `product name`, count(*) as tsp from cleaned_data 
group by `product name` order by tsp desc 
limit 5;




#Highest profit category.

select category, sum(profit) as h_profit from cleaned_data 
group by category 
order by h_profit desc 
limit 5;








