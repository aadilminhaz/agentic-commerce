# Agentic Commerce

## Introduction
A fully agentic shopping experience using Agentic Commerece. The idea is to change the way customer interact and shop on online shops.
Instead of searching, filtering and choosing products from a vast range of navigation and product search, the idea is to make the experience super focused.
A customer would interact with an intuitive and helpful AI UI. Customer asks about a product, without any complex navigation or choosing from a long list of products,
the Agentic system will choose the most relevant product in terms of similarity, popularity and relevance, and show it to the customer.


## Overall Desing

![alt text](images/image.png)

## How to run the project

### Setup

### Run and Test

#### Search your product
curl --location 'localhost:8000/infer' \
--header 'Content-Type: application/json' \
--data '{
	"userId": "001",
    "sessionId": "0001",
    "input": "I want to buy an iphone"
}'

