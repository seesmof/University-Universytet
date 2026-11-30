OKay in the task we have numpy, pandas and sklearn. What does each package have?

- numpy working with numbers
- pandas working with dataframes
- sklearn predicting something

okay i have an idea to make authentication and to make a one to one relationship between client and built-in user.

Okay, I'm feeling a bit overwhelmed. Let's spread this out on a step-by-step basis. I think we need to implement the authentication and authorization because we will need a real clicker page. How do we measure clicking speed by the way? Also, when doing authorization, we need to have certain pages for the admin and certain pages only for the user. Okay, the main question now is not even how to make a sign-off but how to calculate the average clicking speed. Also, we would need to enable matplotlib, which will be shown on a page as a graph.

Okay, so as for the average clicking speed, we need on first click to start a session which will have a stopwatch timer and we will need to calculate the average clicking speed on the run and add it to current sessions data I think

Alrighty we have another problem. It fails to connect to MongoDB. For some reason I really don't like it. Okay yeah the database broke so I need to install it locally let's do it. Also using the what's it called yea TailwindCSS and DaisyUI didn't really work because it upsets the styles that are there with simple CSS. Although I might want to try importing simple CSS at the end. Let's try it now. No it still doesn't work so I'll leave only the simple CSS I think. Okay, thanks be to God we have a plotly thing working. Now what is the next step? Yeah, I think we need authentication and authorization.

One small step. We need a sign up and a login pages and a different content on the main page based on the authorization.

Okay, change of plans. So we consulted with the other team member and we need not do authorization and only have the statistics for the administrator. Also yesterday got an idea from chat that we can do plotly plots and not bother with matplotlib. Also we probably need to maybe use some statistical methods of scikit-learn and maybe some numpy just for the arrays and stuff.

📋 Статус всіх клієнтів
📊 Узагальнені дані всіх клієнтів
📈 Початковий графік

Okay above is the list of emojis for each card, which we can add on the main page. Also I think we can add multiple records of MongoDB, multiple documents.

Okay, we have a new user or rather a new client page. That's nice. Also I wanna somehow to generate the random client, which I don't know how to do. Do we even need it anyway? I think we don't. The most important part is adding plots to the page for which we need multiple... yeah we need to extract the calculations function to a separate function which will give us all clients total clicks and average clicking speed probably and create a new instance a new document in MongoDB. Okay why do we even need the average clicking speed and total clicks from all users?

Okay, let's get unstuck. We have a task to have statistics on the usage of the app. So I was thinking maybe we record the adding of new users or delete of them. This might be a separate table or whatever it's called in the Mongo.

Okay, just added the stuff, the thing. I added pretty much a new document on deletion and on insertion. So yeah.

- [x] Install TailwindCSS and DaisyUI
- [x] Add new user form
- [x] Show general statistics on a page
