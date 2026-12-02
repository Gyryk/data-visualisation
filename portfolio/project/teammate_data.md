---
id: litvis
narrative-schemas:
  - ../../lectures/narrative-schemas/project.yml
elm:
  dependencies:
    gicentre/elm-vegalite: latest
    elm/json: latest
---

```elm {l=hidden}
import Json.Encode
import VegaLite exposing (..)
```

```elm {l=hidden}
driverNames : List String
driverNames =
    [ "Adrian Sutil", "Alessandro Zanardi", "Alex Yoong", "Alexander Albon", "Alexander Rossi", "Alexander Wurz", "Allan McNish", "Andrea Kimi Antonelli", "Andrea Montermini", "André Lotterer", "Anthony Davidson", "Antonio Giovinazzi", "Antônio Pizzonia", "Brendon Hartley", "Bruno Senna", "Carlos Sainz", "Charles Leclerc", "Charles Pic", "Christian Klien", "Christijan Albers", "Cristiano da Matta", "Damon Hill", "Daniel Ricciardo", "Daniil Kvyat", "David Coulthard", "Eddie Irvine", "Enrique Bernoldi", "Esteban Gutiérrez", "Esteban Ocon", "Esteban Tuero", "Felipe Massa", "Felipe Nasr", "Fernando Alonso", "Franck Montagny", "Franco Colapinto", "Gabriel Bortoleto", "Gastón Mazzacane", "George Russell", "Gerhard Berger", "Giancarlo Fisichella", "Gianmaria Bruni", "Gianni Morbidelli", "Giedo van der Garde", "Giorgio Pantano", "Giovanni Lavaggi", "Guanyu Zhou", "Heikki Kovalainen", "Heinz-Harald Frentzen", "Isack Hadjar", "Jack Aitken", "Jack Doohan", "Jacques Villeneuve", "Jaime Alguersuari", "Jan Magnussen", "Jarno Trulli", "Jean Alesi", "Jean-Éric Vergne", "Jenson Button", "Johnny Herbert", "Jolyon Palmer", "Jos Verstappen", "Juan Pablo Montoya", "Jules Bianchi", "Justin Wilson", "Jérôme d'Ambrosio", "Kamui Kobayashi", "Karun Chandhok", "Kazuki Nakajima", "Kevin Magnussen", "Kimi Räikkönen", "Lance Stroll", "Lando Norris", "Lewis Hamilton", "Liam Lawson", "Logan Sargeant", "Luca Badoer", "Lucas di Grassi", "Luciano Burti", "Marc Gené", "Marcus Ericsson", "Mark Webber", "Markus Winkelhock", "Martin Brundle", "Max Chilton", "Max Verstappen", "Michael Schumacher", "Mick Schumacher", "Mika Häkkinen", "Mika Salo", "Narain Karthikeyan", "Nelson Piquet Jr.", "Nicholas Latifi", "Nick Heidfeld", "Nico Hülkenberg", "Nico Rosberg", "Nicola Larini", "Nicolas Kiesa", "Nikita Mazepin", "Norberto Fontana", "Nyck de Vries", "Oliver Bearman", "Olivier Panis", "Oscar Piastri", "Pascal Wehrlein", "Pastor Maldonado", "Patrick Friesacher", "Paul di Resta", "Pedro Diniz", "Pedro Lamy", "Pedro de la Rosa", "Pierre Gasly", "Pietro Fittipaldi", "Ralf Schumacher", "Ralph Firman", "Ricardo Rosset", "Ricardo Zonta", "Rio Haryanto", "Robert Doornbos", "Robert Kubica", "Roberto Merhi", "Romain Grosjean", "Rubens Barrichello", "Sakon Yamamoto", "Scott Speed", "Sebastian Vettel", "Sergey Sirotkin", "Sergio Pérez", "Shinji Nakano", "Stoffel Vandoorne", "Stéphane Sarrazin", "Sébastien Bourdais", "Sébastien Buemi", "Takuma Sato", "Tarso Marques", "Tiago Monteiro", "Timo Glock", "Tomáš Enge", "Toranosuke Takagi", "Ukyo Katayama", "Valtteri Bottas", "Vitaly Petrov", "Vitantonio Liuzzi", "Will Stevens", "Yuji Ide", "Yuki Tsunoda", "Zsolt Baumgartner" ]


observations : Data
observations =
    dataFromJson (Json.Encode.string observationsCsv)
        [ csv, parse (List.map (\field -> ( field, foNum )) [ "season", "round", "age", "prior_starts", "finish", "teammate_finish", "points", "teammate_points", "race_ahead", "qualifying_ahead", "consistent" ]) ]


observationsCsv : String
observationsCsv =
    """season,round,grand_prix,team,driver,teammate,age,prior_starts,finish,teammate_finish,points,teammate_points,race_ahead,qualifying_ahead,consistent
1996,1,Australian Grand Prix,Benetton,Gerhard Berger,Jean Alesi,36,180,,,,,,0,
1996,1,Australian Grand Prix,Benetton,Jean Alesi,Gerhard Berger,31,102,,,,,,1,
1996,1,Australian Grand Prix,Ferrari,Eddie Irvine,Michael Schumacher,30,32,,,,,,1,
1996,1,Australian Grand Prix,Ferrari,Michael Schumacher,Eddie Irvine,27,69,,,,,,0,
1996,1,Australian Grand Prix,Footwork,Jos Verstappen,Ricardo Rosset,24,14,,,,,,1,
1996,1,Australian Grand Prix,Footwork,Ricardo Rosset,Jos Verstappen,27,0,,,,,,0,
1996,1,Australian Grand Prix,Jordan,Martin Brundle,Rubens Barrichello,36,142,,,,,,0,
1996,1,Australian Grand Prix,Jordan,Rubens Barrichello,Martin Brundle,23,49,,,,,,1,
1996,1,Australian Grand Prix,Ligier,Olivier Panis,Pedro Diniz,29,33,7,10,0.0,0.0,1,1,1
1996,1,Australian Grand Prix,Ligier,Pedro Diniz,Olivier Panis,25,17,10,7,0.0,0.0,0,0,0
1996,1,Australian Grand Prix,McLaren,David Coulthard,Mika Häkkinen,24,25,,,,,,0,
1996,1,Australian Grand Prix,McLaren,Mika Häkkinen,David Coulthard,27,63,,,,,,1,
1996,1,Australian Grand Prix,Minardi,Giancarlo Fisichella,Pedro Lamy,23,0,,,,,,1,
1996,1,Australian Grand Prix,Minardi,Pedro Lamy,Giancarlo Fisichella,23,16,,,,,,0,
1996,1,Australian Grand Prix,Sauber,Heinz-Harald Frentzen,Johnny Herbert,28,32,,,,,,1,
1996,1,Australian Grand Prix,Sauber,Johnny Herbert,Heinz-Harald Frentzen,31,80,,,,,,0,
1996,1,Australian Grand Prix,Tyrrell,Mika Salo,Ukyo Katayama,29,19,6,11,1.0,0.0,1,1,1
1996,1,Australian Grand Prix,Tyrrell,Ukyo Katayama,Mika Salo,32,62,11,6,0.0,1.0,0,0,0
1996,1,Australian Grand Prix,Williams,Damon Hill,Jacques Villeneuve,35,51,1,2,10.0,6.0,1,0,1
1996,1,Australian Grand Prix,Williams,Jacques Villeneuve,Damon Hill,24,0,2,1,6.0,10.0,0,1,1
1996,2,Brazilian Grand Prix,Benetton,Gerhard Berger,Jean Alesi,36,181,,,,,,0,
1996,2,Brazilian Grand Prix,Benetton,Jean Alesi,Gerhard Berger,31,103,,,,,,1,
1996,2,Brazilian Grand Prix,Ferrari,Eddie Irvine,Michael Schumacher,30,33,7,3,0.0,4.0,0,0,0
1996,2,Brazilian Grand Prix,Ferrari,Michael Schumacher,Eddie Irvine,27,70,3,7,4.0,0.0,1,1,1
1996,2,Brazilian Grand Prix,Footwork,Jos Verstappen,Ricardo Rosset,24,15,,,,,,1,
1996,2,Brazilian Grand Prix,Footwork,Ricardo Rosset,Jos Verstappen,27,1,,,,,,0,
1996,2,Brazilian Grand Prix,Forti,Andrea Montermini,Luca Badoer,31,16,,,,,,0,
1996,2,Brazilian Grand Prix,Forti,Luca Badoer,Andrea Montermini,25,28,,,,,,1,
1996,2,Brazilian Grand Prix,Jordan,Martin Brundle,Rubens Barrichello,36,143,,,,,,0,
1996,2,Brazilian Grand Prix,Jordan,Rubens Barrichello,Martin Brundle,23,50,,,,,,1,
1996,2,Brazilian Grand Prix,Ligier,Olivier Panis,Pedro Diniz,29,34,6,8,1.0,0.0,1,,1
1996,2,Brazilian Grand Prix,Ligier,Pedro Diniz,Olivier Panis,25,18,8,6,0.0,1.0,0,,0
1996,2,Brazilian Grand Prix,McLaren,David Coulthard,Mika Häkkinen,25,26,,,,,,0,
1996,2,Brazilian Grand Prix,McLaren,Mika Häkkinen,David Coulthard,27,64,,,,,,1,
1996,2,Brazilian Grand Prix,Sauber,Heinz-Harald Frentzen,Johnny Herbert,28,33,,,,,,1,
1996,2,Brazilian Grand Prix,Sauber,Johnny Herbert,Heinz-Harald Frentzen,31,81,,,,,,0,
1996,2,Brazilian Grand Prix,Tyrrell,Mika Salo,Ukyo Katayama,29,20,5,9,2.0,0.0,1,1,1
1996,2,Brazilian Grand Prix,Tyrrell,Ukyo Katayama,Mika Salo,32,63,9,5,0.0,2.0,0,0,0
1996,2,Brazilian Grand Prix,Williams,Damon Hill,Jacques Villeneuve,35,52,,,,,,1,
1996,2,Brazilian Grand Prix,Williams,Jacques Villeneuve,Damon Hill,24,1,,,,,,0,
1996,3,Argentine Grand Prix,Benetton,Gerhard Berger,Jean Alesi,36,182,,,,,,0,
1996,3,Argentine Grand Prix,Benetton,Jean Alesi,Gerhard Berger,31,104,,,,,,1,
1996,3,Argentine Grand Prix,Ferrari,Eddie Irvine,Michael Schumacher,30,34,,,,,,0,
1996,3,Argentine Grand Prix,Ferrari,Michael Schumacher,Eddie Irvine,27,71,,,,,,1,
1996,3,Argentine Grand Prix,Footwork,Jos Verstappen,Ricardo Rosset,24,16,,,,,,1,
1996,3,Argentine Grand Prix,Footwork,Ricardo Rosset,Jos Verstappen,27,2,,,,,,0,
1996,3,Argentine Grand Prix,Forti,Andrea Montermini,Luca Badoer,31,17,,,,,,0,
1996,3,Argentine Grand Prix,Forti,Luca Badoer,Andrea Montermini,25,29,,,,,,1,
1996,3,Argentine Grand Prix,Jordan,Martin Brundle,Rubens Barrichello,36,144,,,,,,0,
1996,3,Argentine Grand Prix,Jordan,Rubens Barrichello,Martin Brundle,23,51,,,,,,1,
1996,3,Argentine Grand Prix,Ligier,Olivier Panis,Pedro Diniz,29,35,,,,,,1,
1996,3,Argentine Grand Prix,Ligier,Pedro Diniz,Olivier Panis,25,19,,,,,,0,
1996,3,Argentine Grand Prix,McLaren,David Coulthard,Mika Häkkinen,25,27,,,,,,0,
1996,3,Argentine Grand Prix,McLaren,Mika Häkkinen,David Coulthard,27,65,,,,,,1,
1996,3,Argentine Grand Prix,Minardi,Pedro Lamy,Tarso Marques,24,18,,,,,,0,
1996,3,Argentine Grand Prix,Minardi,Tarso Marques,Pedro Lamy,20,1,,,,,,1,
1996,3,Argentine Grand Prix,Sauber,Heinz-Harald Frentzen,Johnny Herbert,28,34,,,,,,1,
1996,3,Argentine Grand Prix,Sauber,Johnny Herbert,Heinz-Harald Frentzen,31,82,,,,,,0,
1996,3,Argentine Grand Prix,Tyrrell,Mika Salo,Ukyo Katayama,29,21,,,,,,0,
1996,3,Argentine Grand Prix,Tyrrell,Ukyo Katayama,Mika Salo,32,64,,,,,,1,
1996,3,Argentine Grand Prix,Williams,Damon Hill,Jacques Villeneuve,35,53,1,2,10.0,6.0,1,1,1
1996,3,Argentine Grand Prix,Williams,Jacques Villeneuve,Damon Hill,24,2,2,1,6.0,10.0,0,0,1
1996,4,European Grand Prix,Benetton,Gerhard Berger,Jean Alesi,36,183,,,,,,0,
1996,4,European Grand Prix,Benetton,Jean Alesi,Gerhard Berger,31,105,,,,,,1,
1996,4,European Grand Prix,Ferrari,Eddie Irvine,Michael Schumacher,30,35,,,,,,0,
1996,4,European Grand Prix,Ferrari,Michael Schumacher,Eddie Irvine,27,72,,,,,,1,
1996,4,European Grand Prix,Footwork,Jos Verstappen,Ricardo Rosset,24,17,,,,,,1,
1996,4,European Grand Prix,Footwork,Ricardo Rosset,Jos Verstappen,27,3,,,,,,0,
1996,4,European Grand Prix,Jordan,Martin Brundle,Rubens Barrichello,36,145,6,5,1.0,2.0,0,0,1
1996,4,European Grand Prix,Jordan,Rubens Barrichello,Martin Brundle,23,52,5,6,2.0,1.0,1,1,1
1996,4,European Grand Prix,Ligier,Olivier Panis,Pedro Diniz,29,36,,,,,,1,
1996,4,European Grand Prix,Ligier,Pedro Diniz,Olivier Panis,25,20,,,,,,0,
1996,4,European Grand Prix,McLaren,David Coulthard,Mika Häkkinen,25,28,3,8,4.0,0.0,1,1,1
1996,4,European Grand Prix,McLaren,Mika Häkkinen,David Coulthard,27,66,8,3,0.0,4.0,0,0,0
1996,4,European Grand Prix,Minardi,Giancarlo Fisichella,Pedro Lamy,23,1,13,12,0.0,0.0,0,1,1
1996,4,European Grand Prix,Minardi,Pedro Lamy,Giancarlo Fisichella,24,19,12,13,0.0,0.0,1,0,1
1996,4,European Grand Prix,Sauber,Heinz-Harald Frentzen,Johnny Herbert,28,35,,,,,,1,
1996,4,European Grand Prix,Sauber,Johnny Herbert,Heinz-Harald Frentzen,31,83,,,,,,0,
1996,4,European Grand Prix,Tyrrell,Mika Salo,Ukyo Katayama,29,22,,,,,,1,
1996,4,European Grand Prix,Tyrrell,Ukyo Katayama,Mika Salo,32,65,,,,,,0,
1996,4,European Grand Prix,Williams,Damon Hill,Jacques Villeneuve,35,54,4,1,3.0,10.0,0,1,0
1996,4,European Grand Prix,Williams,Jacques Villeneuve,Damon Hill,25,3,1,4,10.0,3.0,1,0,1
1996,5,San Marino Grand Prix,Benetton,Gerhard Berger,Jean Alesi,36,184,3,6,4.0,1.0,1,0,1
1996,5,San Marino Grand Prix,Benetton,Jean Alesi,Gerhard Berger,31,106,6,3,1.0,4.0,0,1,0
1996,5,San Marino Grand Prix,Ferrari,Eddie Irvine,Michael Schumacher,30,36,4,2,3.0,6.0,0,0,0
1996,5,San Marino Grand Prix,Ferrari,Michael Schumacher,Eddie Irvine,27,73,2,4,6.0,3.0,1,1,1
1996,5,San Marino Grand Prix,Footwork,Jos Verstappen,Ricardo Rosset,24,18,,,,,,1,
1996,5,San Marino Grand Prix,Footwork,Ricardo Rosset,Jos Verstappen,27,4,,,,,,0,
1996,5,San Marino Grand Prix,Jordan,Martin Brundle,Rubens Barrichello,36,146,,,,,,0,
1996,5,San Marino Grand Prix,Jordan,Rubens Barrichello,Martin Brundle,23,53,,,,,,1,
1996,5,San Marino Grand Prix,Ligier,Olivier Panis,Pedro Diniz,29,37,,,,,,1,
1996,5,San Marino Grand Prix,Ligier,Pedro Diniz,Olivier Panis,25,21,,,,,,0,
1996,5,San Marino Grand Prix,McLaren,David Coulthard,Mika Häkkinen,25,29,,,,,,1,
1996,5,San Marino Grand Prix,McLaren,Mika Häkkinen,David Coulthard,27,67,,,,,,0,
1996,5,San Marino Grand Prix,Minardi,Giancarlo Fisichella,Pedro Lamy,23,2,,,,,,0,
1996,5,San Marino Grand Prix,Minardi,Pedro Lamy,Giancarlo Fisichella,24,20,,,,,,1,
1996,5,San Marino Grand Prix,Sauber,Heinz-Harald Frentzen,Johnny Herbert,28,36,,,,,,1,
1996,5,San Marino Grand Prix,Sauber,Johnny Herbert,Heinz-Harald Frentzen,31,84,,,,,,0,
1996,5,San Marino Grand Prix,Tyrrell,Mika Salo,Ukyo Katayama,29,23,,,,,,1,
1996,5,San Marino Grand Prix,Tyrrell,Ukyo Katayama,Mika Salo,32,66,,,,,,0,
1996,5,San Marino Grand Prix,Williams,Damon Hill,Jacques Villeneuve,35,55,,,,,,1,
1996,5,San Marino Grand Prix,Williams,Jacques Villeneuve,Damon Hill,25,4,,,,,,0,
1996,6,Monaco Grand Prix,Benetton,Gerhard Berger,Jean Alesi,36,185,,,,,,0,
1996,6,Monaco Grand Prix,Benetton,Jean Alesi,Gerhard Berger,31,107,,,,,,1,
1996,6,Monaco Grand Prix,Ferrari,Eddie Irvine,Michael Schumacher,30,37,,,,,,0,
1996,6,Monaco Grand Prix,Ferrari,Michael Schumacher,Eddie Irvine,27,74,,,,,,1,
1996,6,Monaco Grand Prix,Footwork,Jos Verstappen,Ricardo Rosset,24,19,,,,,,1,
1996,6,Monaco Grand Prix,Footwork,Ricardo Rosset,Jos Verstappen,27,5,,,,,,0,
1996,6,Monaco Grand Prix,Forti,Andrea Montermini,Luca Badoer,31,18,,,,,,0,
1996,6,Monaco Grand Prix,Forti,Luca Badoer,Andrea Montermini,25,31,,,,,,1,
1996,6,Monaco Grand Prix,Jordan,Martin Brundle,Rubens Barrichello,36,147,,,,,,0,
1996,6,Monaco Grand Prix,Jordan,Rubens Barrichello,Martin Brundle,23,54,,,,,,1,
1996,6,Monaco Grand Prix,Ligier,Olivier Panis,Pedro Diniz,29,38,,,,,,1,
1996,6,Monaco Grand Prix,Ligier,Pedro Diniz,Olivier Panis,25,22,,,,,,0,
1996,6,Monaco Grand Prix,McLaren,David Coulthard,Mika Häkkinen,25,30,,,,,,1,
1996,6,Monaco Grand Prix,McLaren,Mika Häkkinen,David Coulthard,27,68,,,,,,0,
1996,6,Monaco Grand Prix,Minardi,Giancarlo Fisichella,Pedro Lamy,23,3,,,,,,1,
1996,6,Monaco Grand Prix,Minardi,Pedro Lamy,Giancarlo Fisichella,24,21,,,,,,0,
1996,6,Monaco Grand Prix,Sauber,Heinz-Harald Frentzen,Johnny Herbert,29,37,,,,,,1,
1996,6,Monaco Grand Prix,Sauber,Johnny Herbert,Heinz-Harald Frentzen,31,85,,,,,,0,
1996,6,Monaco Grand Prix,Tyrrell,Mika Salo,Ukyo Katayama,29,24,,,,,,1,
1996,6,Monaco Grand Prix,Tyrrell,Ukyo Katayama,Mika Salo,32,67,,,,,,0,
1996,6,Monaco Grand Prix,Williams,Damon Hill,Jacques Villeneuve,35,56,,,,,,1,
1996,6,Monaco Grand Prix,Williams,Jacques Villeneuve,Damon Hill,25,5,,,,,,0,
1996,7,Spanish Grand Prix,Benetton,Gerhard Berger,Jean Alesi,36,186,,,,,,0,
1996,7,Spanish Grand Prix,Benetton,Jean Alesi,Gerhard Berger,31,108,,,,,,1,
1996,7,Spanish Grand Prix,Ferrari,Eddie Irvine,Michael Schumacher,30,38,,,,,,0,
1996,7,Spanish Grand Prix,Ferrari,Michael Schumacher,Eddie Irvine,27,75,,,,,,1,
1996,7,Spanish Grand Prix,Footwork,Jos Verstappen,Ricardo Rosset,24,20,,,,,,1,
1996,7,Spanish Grand Prix,Footwork,Ricardo Rosset,Jos Verstappen,27,6,,,,,,0,
1996,7,Spanish Grand Prix,Jordan,Martin Brundle,Rubens Barrichello,37,148,,,,,,0,
1996,7,Spanish Grand Prix,Jordan,Rubens Barrichello,Martin Brundle,24,55,,,,,,1,
1996,7,Spanish Grand Prix,Ligier,Olivier Panis,Pedro Diniz,29,39,,,,,,1,
1996,7,Spanish Grand Prix,Ligier,Pedro Diniz,Olivier Panis,26,23,,,,,,0,
1996,7,Spanish Grand Prix,McLaren,David Coulthard,Mika Häkkinen,25,31,,,,,,0,
1996,7,Spanish Grand Prix,McLaren,Mika Häkkinen,David Coulthard,27,69,,,,,,1,
1996,7,Spanish Grand Prix,Minardi,Giancarlo Fisichella,Pedro Lamy,23,4,,,,,,0,
1996,7,Spanish Grand Prix,Minardi,Pedro Lamy,Giancarlo Fisichella,24,22,,,,,,1,
1996,7,Spanish Grand Prix,Sauber,Heinz-Harald Frentzen,Johnny Herbert,29,37,,,,,,0,
1996,7,Spanish Grand Prix,Sauber,Johnny Herbert,Heinz-Harald Frentzen,31,86,,,,,,1,
1996,7,Spanish Grand Prix,Tyrrell,Mika Salo,Ukyo Katayama,29,25,,,,,,1,
1996,7,Spanish Grand Prix,Tyrrell,Ukyo Katayama,Mika Salo,33,68,,,,,,0,
1996,7,Spanish Grand Prix,Williams,Damon Hill,Jacques Villeneuve,35,57,,,,,,1,
1996,7,Spanish Grand Prix,Williams,Jacques Villeneuve,Damon Hill,25,6,,,,,,0,
1996,8,Canadian Grand Prix,McLaren,David Coulthard,Mika Häkkinen,25,32,4,5,3.0,2.0,1,,1
1996,8,Canadian Grand Prix,McLaren,Mika Häkkinen,David Coulthard,27,70,5,4,2.0,3.0,0,,1
1996,8,Canadian Grand Prix,Williams,Damon Hill,Jacques Villeneuve,35,58,1,2,10.0,6.0,1,,1
1996,8,Canadian Grand Prix,Williams,Jacques Villeneuve,Damon Hill,25,7,2,1,6.0,10.0,0,,1
1996,9,French Grand Prix,Benetton,Gerhard Berger,Jean Alesi,36,188,4,3,3.0,4.0,0,,1
1996,9,French Grand Prix,Benetton,Jean Alesi,Gerhard Berger,32,110,3,4,4.0,3.0,1,,1
1996,9,French Grand Prix,Jordan,Martin Brundle,Rubens Barrichello,37,150,8,9,0.0,0.0,1,,1
1996,9,French Grand Prix,Jordan,Rubens Barrichello,Martin Brundle,24,57,9,8,0.0,0.0,0,,1
1996,9,French Grand Prix,McLaren,David Coulthard,Mika Häkkinen,25,33,6,5,1.0,2.0,0,,1
1996,9,French Grand Prix,McLaren,Mika Häkkinen,David Coulthard,27,71,5,6,2.0,1.0,1,,1
1996,9,French Grand Prix,Williams,Damon Hill,Jacques Villeneuve,35,59,1,2,10.0,6.0,1,,1
1996,9,French Grand Prix,Williams,Jacques Villeneuve,Damon Hill,25,8,2,1,6.0,10.0,0,,1
1996,10,British Grand Prix,Jordan,Martin Brundle,Rubens Barrichello,37,151,6,4,1.0,3.0,0,,0
1996,10,British Grand Prix,Jordan,Rubens Barrichello,Martin Brundle,24,58,4,6,3.0,1.0,1,,1
1996,10,British Grand Prix,McLaren,David Coulthard,Mika Häkkinen,25,34,5,3,2.0,4.0,0,,0
1996,10,British Grand Prix,McLaren,Mika Häkkinen,David Coulthard,27,72,3,5,4.0,2.0,1,,1
1996,10,British Grand Prix,Sauber,Heinz-Harald Frentzen,Johnny Herbert,29,40,8,9,0.0,0.0,1,,1
1996,10,British Grand Prix,Sauber,Johnny Herbert,Heinz-Harald Frentzen,32,89,9,8,0.0,0.0,0,,1
1996,11,German Grand Prix,Jordan,Martin Brundle,Rubens Barrichello,37,152,10,6,0.0,1.0,0,,0
1996,11,German Grand Prix,Jordan,Rubens Barrichello,Martin Brundle,24,59,6,10,1.0,0.0,1,,1
1996,11,German Grand Prix,Williams,Damon Hill,Jacques Villeneuve,35,61,1,3,10.0,4.0,1,,1
1996,11,German Grand Prix,Williams,Jacques Villeneuve,Damon Hill,25,10,3,1,4.0,10.0,0,,0
1996,12,Hungarian Grand Prix,Williams,Damon Hill,Jacques Villeneuve,35,62,2,1,6.0,10.0,0,,1
1996,12,Hungarian Grand Prix,Williams,Jacques Villeneuve,Damon Hill,25,11,1,2,10.0,6.0,1,,1
1996,13,Belgian Grand Prix,Benetton,Gerhard Berger,Jean Alesi,36,192,6,4,1.0,3.0,0,,0
1996,13,Belgian Grand Prix,Benetton,Jean Alesi,Gerhard Berger,32,114,4,6,3.0,1.0,1,,1
1996,13,Belgian Grand Prix,Tyrrell,Mika Salo,Ukyo Katayama,29,31,7,8,0.0,0.0,1,,1
1996,13,Belgian Grand Prix,Tyrrell,Ukyo Katayama,Mika Salo,33,74,8,7,0.0,0.0,0,,1
1996,13,Belgian Grand Prix,Williams,Damon Hill,Jacques Villeneuve,35,63,5,2,2.0,6.0,0,,0
1996,13,Belgian Grand Prix,Williams,Jacques Villeneuve,Damon Hill,25,12,2,5,6.0,2.0,1,,1
1996,14,Italian Grand Prix,Jordan,Martin Brundle,Rubens Barrichello,37,155,4,5,3.0,2.0,1,,1
1996,14,Italian Grand Prix,Jordan,Rubens Barrichello,Martin Brundle,24,62,5,4,2.0,3.0,0,,1
1996,15,Portuguese Grand Prix,Benetton,Gerhard Berger,Jean Alesi,37,194,6,4,1.0,3.0,0,,0
1996,15,Portuguese Grand Prix,Benetton,Jean Alesi,Gerhard Berger,32,116,4,6,3.0,1.0,1,,1
1996,15,Portuguese Grand Prix,Ferrari,Eddie Irvine,Michael Schumacher,30,46,5,3,2.0,4.0,0,,0
1996,15,Portuguese Grand Prix,Ferrari,Michael Schumacher,Eddie Irvine,27,82,3,5,4.0,2.0,1,,1
1996,15,Portuguese Grand Prix,Minardi,Giovanni Lavaggi,Pedro Lamy,38,6,15,16,0.0,0.0,1,,1
1996,15,Portuguese Grand Prix,Minardi,Pedro Lamy,Giovanni Lavaggi,24,30,16,15,0.0,0.0,0,,1
1996,15,Portuguese Grand Prix,Sauber,Heinz-Harald Frentzen,Johnny Herbert,29,45,7,8,0.0,0.0,1,,1
1996,15,Portuguese Grand Prix,Sauber,Johnny Herbert,Heinz-Harald Frentzen,32,94,8,7,0.0,0.0,0,,1
1996,15,Portuguese Grand Prix,Tyrrell,Mika Salo,Ukyo Katayama,29,33,11,12,0.0,0.0,1,,1
1996,15,Portuguese Grand Prix,Tyrrell,Ukyo Katayama,Mika Salo,33,76,12,11,0.0,0.0,0,,1
1996,15,Portuguese Grand Prix,Williams,Damon Hill,Jacques Villeneuve,36,65,2,1,6.0,10.0,0,,1
1996,15,Portuguese Grand Prix,Williams,Jacques Villeneuve,Damon Hill,25,14,1,2,10.0,6.0,1,,1
1996,16,Japanese Grand Prix,Footwork,Jos Verstappen,Ricardo Rosset,24,29,11,13,0.0,0.0,1,,1
1996,16,Japanese Grand Prix,Footwork,Ricardo Rosset,Jos Verstappen,28,15,13,11,0.0,0.0,0,,0
1996,16,Japanese Grand Prix,Jordan,Martin Brundle,Rubens Barrichello,37,157,5,9,2.0,0.0,1,,1
1996,16,Japanese Grand Prix,Jordan,Rubens Barrichello,Martin Brundle,24,64,9,5,0.0,2.0,0,,0
1996,16,Japanese Grand Prix,McLaren,David Coulthard,Mika Häkkinen,25,40,8,3,0.0,4.0,0,,0
1996,16,Japanese Grand Prix,McLaren,Mika Häkkinen,David Coulthard,28,78,3,8,4.0,0.0,1,,1
1996,16,Japanese Grand Prix,Sauber,Heinz-Harald Frentzen,Johnny Herbert,29,46,6,10,1.0,0.0,1,,1
1996,16,Japanese Grand Prix,Sauber,Johnny Herbert,Heinz-Harald Frentzen,32,95,10,6,0.0,1.0,0,,0
1997,1,Australian Grand Prix,Arrows,Damon Hill,Pedro Diniz,36,67,,,,,,1,
1997,1,Australian Grand Prix,Arrows,Pedro Diniz,Damon Hill,26,33,,,,,,0,
1997,1,Australian Grand Prix,Benetton,Gerhard Berger,Jean Alesi,37,196,,,,,,0,
1997,1,Australian Grand Prix,Benetton,Jean Alesi,Gerhard Berger,32,118,,,,,,1,
1997,1,Australian Grand Prix,Ferrari,Eddie Irvine,Michael Schumacher,31,48,,,,,,0,
1997,1,Australian Grand Prix,Ferrari,Michael Schumacher,Eddie Irvine,28,84,,,,,,1,
1997,1,Australian Grand Prix,Jordan,Giancarlo Fisichella,Ralf Schumacher,24,8,,,,,,0,
1997,1,Australian Grand Prix,Jordan,Ralf Schumacher,Giancarlo Fisichella,21,0,,,,,,1,
1997,1,Australian Grand Prix,McLaren,David Coulthard,Mika Häkkinen,25,41,1,3,10.0,4.0,1,1,1
1997,1,Australian Grand Prix,McLaren,Mika Häkkinen,David Coulthard,28,79,3,1,4.0,10.0,0,0,0
1997,1,Australian Grand Prix,Minardi,Jarno Trulli,Ukyo Katayama,22,0,,,,,,0,
1997,1,Australian Grand Prix,Minardi,Ukyo Katayama,Jarno Trulli,33,78,,,,,,1,
1997,1,Australian Grand Prix,Prost,Olivier Panis,Shinji Nakano,30,49,5,7,2.0,0.0,1,1,1
1997,1,Australian Grand Prix,Prost,Shinji Nakano,Olivier Panis,25,0,7,5,0.0,2.0,0,0,0
1997,1,Australian Grand Prix,Sauber,Johnny Herbert,Nicola Larini,32,96,,,,,,1,
1997,1,Australian Grand Prix,Sauber,Nicola Larini,Johnny Herbert,32,45,,,,,,0,
1997,1,Australian Grand Prix,Stewart,Jan Magnussen,Rubens Barrichello,23,1,,,,,,0,
1997,1,Australian Grand Prix,Stewart,Rubens Barrichello,Jan Magnussen,24,65,,,,,,1,
1997,1,Australian Grand Prix,Tyrrell,Jos Verstappen,Mika Salo,25,30,,,,,,0,
1997,1,Australian Grand Prix,Tyrrell,Mika Salo,Jos Verstappen,30,35,,,,,,1,
1997,1,Australian Grand Prix,Williams,Heinz-Harald Frentzen,Jacques Villeneuve,29,47,,,,,,0,
1997,1,Australian Grand Prix,Williams,Jacques Villeneuve,Heinz-Harald Frentzen,25,16,,,,,,1,
1997,2,Brazilian Grand Prix,Arrows,Damon Hill,Pedro Diniz,36,67,,,,,,1,
1997,2,Brazilian Grand Prix,Arrows,Pedro Diniz,Damon Hill,26,34,,,,,,0,
1997,2,Brazilian Grand Prix,Benetton,Gerhard Berger,Jean Alesi,37,197,2,6,6.0,1.0,1,1,1
1997,2,Brazilian Grand Prix,Benetton,Jean Alesi,Gerhard Berger,32,119,6,2,1.0,6.0,0,0,0
1997,2,Brazilian Grand Prix,Ferrari,Eddie Irvine,Michael Schumacher,31,49,16,5,0.0,2.0,0,0,0
1997,2,Brazilian Grand Prix,Ferrari,Michael Schumacher,Eddie Irvine,28,85,5,16,2.0,0.0,1,1,1
1997,2,Brazilian Grand Prix,Jordan,Giancarlo Fisichella,Ralf Schumacher,24,9,,,,,,1,
1997,2,Brazilian Grand Prix,Jordan,Ralf Schumacher,Giancarlo Fisichella,21,1,,,,,,0,
1997,2,Brazilian Grand Prix,McLaren,David Coulthard,Mika Häkkinen,26,42,10,4,0.0,3.0,0,0,0
1997,2,Brazilian Grand Prix,McLaren,Mika Häkkinen,David Coulthard,28,80,4,10,3.0,0.0,1,1,1
1997,2,Brazilian Grand Prix,Minardi,Jarno Trulli,Ukyo Katayama,22,1,12,18,0.0,0.0,1,1,1
1997,2,Brazilian Grand Prix,Minardi,Ukyo Katayama,Jarno Trulli,33,79,18,12,0.0,0.0,0,0,0
1997,2,Brazilian Grand Prix,Prost,Olivier Panis,Shinji Nakano,30,50,3,14,4.0,0.0,1,1,1
1997,2,Brazilian Grand Prix,Prost,Shinji Nakano,Olivier Panis,25,1,14,3,0.0,4.0,0,0,0
1997,2,Brazilian Grand Prix,Sauber,Johnny Herbert,Nicola Larini,32,97,7,11,0.0,0.0,1,1,1
1997,2,Brazilian Grand Prix,Sauber,Nicola Larini,Johnny Herbert,33,46,11,7,0.0,0.0,0,0,0
1997,2,Brazilian Grand Prix,Stewart,Jan Magnussen,Rubens Barrichello,23,2,,,,,,0,
1997,2,Brazilian Grand Prix,Stewart,Rubens Barrichello,Jan Magnussen,24,66,,,,,,1,
1997,2,Brazilian Grand Prix,Tyrrell,Jos Verstappen,Mika Salo,25,31,15,13,0.0,0.0,0,1,0
1997,2,Brazilian Grand Prix,Tyrrell,Mika Salo,Jos Verstappen,30,36,13,15,0.0,0.0,1,0,1
1997,2,Brazilian Grand Prix,Williams,Heinz-Harald Frentzen,Jacques Villeneuve,29,48,9,1,0.0,10.0,0,0,0
1997,2,Brazilian Grand Prix,Williams,Jacques Villeneuve,Heinz-Harald Frentzen,25,17,1,9,10.0,0.0,1,1,1
1997,3,Argentine Grand Prix,Arrows,Damon Hill,Pedro Diniz,36,68,,,,,,1,
1997,3,Argentine Grand Prix,Arrows,Pedro Diniz,Damon Hill,26,35,,,,,,0,
1997,3,Argentine Grand Prix,Benetton,Gerhard Berger,Jean Alesi,37,198,6,7,1.0,0.0,1,0,1
1997,3,Argentine Grand Prix,Benetton,Jean Alesi,Gerhard Berger,32,120,7,6,0.0,1.0,0,1,1
1997,3,Argentine Grand Prix,Ferrari,Eddie Irvine,Michael Schumacher,31,50,,,,,,0,
1997,3,Argentine Grand Prix,Ferrari,Michael Schumacher,Eddie Irvine,28,86,,,,,,1,
1997,3,Argentine Grand Prix,Jordan,Giancarlo Fisichella,Ralf Schumacher,24,10,,,,,,0,
1997,3,Argentine Grand Prix,Jordan,Ralf Schumacher,Giancarlo Fisichella,21,2,,,,,,1,
1997,3,Argentine Grand Prix,McLaren,David Coulthard,Mika Häkkinen,26,43,,,,,,1,
1997,3,Argentine Grand Prix,McLaren,Mika Häkkinen,David Coulthard,28,81,,,,,,0,
1997,3,Argentine Grand Prix,Minardi,Jarno Trulli,Ukyo Katayama,22,2,,,,,,1,
1997,3,Argentine Grand Prix,Minardi,Ukyo Katayama,Jarno Trulli,33,80,,,,,,0,
1997,3,Argentine Grand Prix,Prost,Olivier Panis,Shinji Nakano,30,51,,,,,,1,
1997,3,Argentine Grand Prix,Prost,Shinji Nakano,Olivier Panis,26,2,,,,,,0,
1997,3,Argentine Grand Prix,Sauber,Johnny Herbert,Nicola Larini,32,98,,,,,,1,
1997,3,Argentine Grand Prix,Sauber,Nicola Larini,Johnny Herbert,33,47,,,,,,0,
1997,3,Argentine Grand Prix,Stewart,Jan Magnussen,Rubens Barrichello,23,3,,,,,,0,
1997,3,Argentine Grand Prix,Stewart,Rubens Barrichello,Jan Magnussen,24,67,,,,,,1,
1997,3,Argentine Grand Prix,Tyrrell,Jos Verstappen,Mika Salo,25,32,,,,,,1,
1997,3,Argentine Grand Prix,Tyrrell,Mika Salo,Jos Verstappen,30,37,,,,,,0,
1997,3,Argentine Grand Prix,Williams,Heinz-Harald Frentzen,Jacques Villeneuve,29,49,,,,,,0,
1997,3,Argentine Grand Prix,Williams,Jacques Villeneuve,Heinz-Harald Frentzen,26,18,,,,,,1,
1997,4,San Marino Grand Prix,Arrows,Damon Hill,Pedro Diniz,36,69,,,,,,1,
1997,4,San Marino Grand Prix,Arrows,Pedro Diniz,Damon Hill,26,36,,,,,,0,
1997,4,San Marino Grand Prix,Benetton,Gerhard Berger,Jean Alesi,37,199,,,,,,1,
1997,4,San Marino Grand Prix,Benetton,Jean Alesi,Gerhard Berger,32,121,,,,,,0,
1997,4,San Marino Grand Prix,Ferrari,Eddie Irvine,Michael Schumacher,31,51,3,2,4.0,6.0,0,0,1
1997,4,San Marino Grand Prix,Ferrari,Michael Schumacher,Eddie Irvine,28,87,2,3,6.0,4.0,1,1,1
1997,4,San Marino Grand Prix,Jordan,Giancarlo Fisichella,Ralf Schumacher,24,11,,,,,,0,
1997,4,San Marino Grand Prix,Jordan,Ralf Schumacher,Giancarlo Fisichella,21,3,,,,,,1,
1997,4,San Marino Grand Prix,McLaren,David Coulthard,Mika Häkkinen,26,44,,,,,,0,
1997,4,San Marino Grand Prix,McLaren,Mika Häkkinen,David Coulthard,28,82,,,,,,1,
1997,4,San Marino Grand Prix,Minardi,Jarno Trulli,Ukyo Katayama,22,3,,,,,,1,
1997,4,San Marino Grand Prix,Minardi,Ukyo Katayama,Jarno Trulli,33,81,,,,,,0,
1997,4,San Marino Grand Prix,Prost,Olivier Panis,Shinji Nakano,30,52,,,,,,1,
1997,4,San Marino Grand Prix,Prost,Shinji Nakano,Olivier Panis,26,3,,,,,,0,
1997,4,San Marino Grand Prix,Sauber,Johnny Herbert,Nicola Larini,32,99,,,,,,1,
1997,4,San Marino Grand Prix,Sauber,Nicola Larini,Johnny Herbert,33,48,,,,,,0,
1997,4,San Marino Grand Prix,Stewart,Jan Magnussen,Rubens Barrichello,23,4,,,,,,0,
1997,4,San Marino Grand Prix,Stewart,Rubens Barrichello,Jan Magnussen,24,68,,,,,,1,
1997,4,San Marino Grand Prix,Tyrrell,Jos Verstappen,Mika Salo,25,33,10,9,0.0,0.0,0,0,1
1997,4,San Marino Grand Prix,Tyrrell,Mika Salo,Jos Verstappen,30,38,9,10,0.0,0.0,1,1,1
1997,4,San Marino Grand Prix,Williams,Heinz-Harald Frentzen,Jacques Villeneuve,29,50,,,,,,0,
1997,4,San Marino Grand Prix,Williams,Jacques Villeneuve,Heinz-Harald Frentzen,26,19,,,,,,1,
1997,5,Monaco Grand Prix,Arrows,Damon Hill,Pedro Diniz,36,70,,,,,,1,
1997,5,Monaco Grand Prix,Arrows,Pedro Diniz,Damon Hill,26,37,,,,,,0,
1997,5,Monaco Grand Prix,Benetton,Gerhard Berger,Jean Alesi,37,200,,,,,,0,
1997,5,Monaco Grand Prix,Benetton,Jean Alesi,Gerhard Berger,32,122,,,,,,1,
1997,5,Monaco Grand Prix,Ferrari,Eddie Irvine,Michael Schumacher,31,52,3,1,4.0,10.0,0,0,0
1997,5,Monaco Grand Prix,Ferrari,Michael Schumacher,Eddie Irvine,28,88,1,3,10.0,4.0,1,1,1
1997,5,Monaco Grand Prix,Jordan,Giancarlo Fisichella,Ralf Schumacher,24,12,,,,,,1,
1997,5,Monaco Grand Prix,Jordan,Ralf Schumacher,Giancarlo Fisichella,21,4,,,,,,0,
1997,5,Monaco Grand Prix,McLaren,David Coulthard,Mika Häkkinen,26,45,,,,,,1,
1997,5,Monaco Grand Prix,McLaren,Mika Häkkinen,David Coulthard,28,83,,,,,,0,
1997,5,Monaco Grand Prix,Minardi,Jarno Trulli,Ukyo Katayama,22,3,,,,,,1,
1997,5,Monaco Grand Prix,Minardi,Ukyo Katayama,Jarno Trulli,33,82,,,,,,0,
1997,5,Monaco Grand Prix,Prost,Olivier Panis,Shinji Nakano,30,53,,,,,,1,
1997,5,Monaco Grand Prix,Prost,Shinji Nakano,Olivier Panis,26,4,,,,,,0,
1997,5,Monaco Grand Prix,Sauber,Johnny Herbert,Nicola Larini,32,100,,,,,,1,
1997,5,Monaco Grand Prix,Sauber,Nicola Larini,Johnny Herbert,33,49,,,,,,0,
1997,5,Monaco Grand Prix,Stewart,Jan Magnussen,Rubens Barrichello,23,5,7,2,0.0,6.0,0,0,0
1997,5,Monaco Grand Prix,Stewart,Rubens Barrichello,Jan Magnussen,24,69,2,7,6.0,0.0,1,1,1
1997,5,Monaco Grand Prix,Tyrrell,Jos Verstappen,Mika Salo,25,34,8,5,0.0,2.0,0,0,0
1997,5,Monaco Grand Prix,Tyrrell,Mika Salo,Jos Verstappen,30,39,5,8,2.0,0.0,1,1,1
1997,5,Monaco Grand Prix,Williams,Heinz-Harald Frentzen,Jacques Villeneuve,29,51,,,,,,1,
1997,5,Monaco Grand Prix,Williams,Jacques Villeneuve,Heinz-Harald Frentzen,26,20,,,,,,0,
1997,6,Spanish Grand Prix,Arrows,Damon Hill,Pedro Diniz,36,71,,,,,,1,
1997,6,Spanish Grand Prix,Arrows,Pedro Diniz,Damon Hill,27,38,,,,,,0,
1997,6,Spanish Grand Prix,Benetton,Gerhard Berger,Jean Alesi,37,201,10,3,0.0,4.0,0,0,0
1997,6,Spanish Grand Prix,Benetton,Jean Alesi,Gerhard Berger,32,123,3,10,4.0,0.0,1,1,1
1997,6,Spanish Grand Prix,Ferrari,Eddie Irvine,Michael Schumacher,31,53,12,4,0.0,3.0,0,0,0
1997,6,Spanish Grand Prix,Ferrari,Michael Schumacher,Eddie Irvine,28,89,4,12,3.0,0.0,1,1,1
1997,6,Spanish Grand Prix,Jordan,Giancarlo Fisichella,Ralf Schumacher,24,13,,,,,,1,
1997,6,Spanish Grand Prix,Jordan,Ralf Schumacher,Giancarlo Fisichella,21,5,,,,,,0,
1997,6,Spanish Grand Prix,McLaren,David Coulthard,Mika Häkkinen,26,46,6,7,1.0,0.0,1,1,1
1997,6,Spanish Grand Prix,McLaren,Mika Häkkinen,David Coulthard,28,84,7,6,0.0,1.0,0,0,1
1997,6,Spanish Grand Prix,Minardi,Jarno Trulli,Ukyo Katayama,22,4,,,,,,1,
1997,6,Spanish Grand Prix,Minardi,Ukyo Katayama,Jarno Trulli,33,83,,,,,,0,
1997,6,Spanish Grand Prix,Prost,Olivier Panis,Shinji Nakano,30,54,,,,,,1,
1997,6,Spanish Grand Prix,Prost,Shinji Nakano,Olivier Panis,26,5,,,,,,0,
1997,6,Spanish Grand Prix,Sauber,Gianni Morbidelli,Johnny Herbert,29,60,14,5,0.0,2.0,0,0,0
1997,6,Spanish Grand Prix,Sauber,Johnny Herbert,Gianni Morbidelli,32,101,5,14,2.0,0.0,1,1,1
1997,6,Spanish Grand Prix,Stewart,Jan Magnussen,Rubens Barrichello,23,6,,,,,,0,
1997,6,Spanish Grand Prix,Stewart,Rubens Barrichello,Jan Magnussen,25,70,,,,,,1,
1997,6,Spanish Grand Prix,Tyrrell,Jos Verstappen,Mika Salo,25,35,,,,,,0,
1997,6,Spanish Grand Prix,Tyrrell,Mika Salo,Jos Verstappen,30,40,,,,,,1,
1997,6,Spanish Grand Prix,Williams,Heinz-Harald Frentzen,Jacques Villeneuve,30,52,8,1,0.0,10.0,0,0,0
1997,6,Spanish Grand Prix,Williams,Jacques Villeneuve,Heinz-Harald Frentzen,26,21,1,8,10.0,0.0,1,1,1
1997,7,Canadian Grand Prix,Arrows,Damon Hill,Pedro Diniz,36,72,9,8,0.0,0.0,0,1,1
1997,7,Canadian Grand Prix,Arrows,Pedro Diniz,Damon Hill,27,39,8,9,0.0,0.0,1,0,1
1997,7,Canadian Grand Prix,Benetton,Alexander Wurz,Jean Alesi,23,0,,,,,,0,
1997,7,Canadian Grand Prix,Benetton,Jean Alesi,Alexander Wurz,33,124,,,,,,1,
1997,7,Canadian Grand Prix,Ferrari,Eddie Irvine,Michael Schumacher,31,54,,,,,,0,
1997,7,Canadian Grand Prix,Ferrari,Michael Schumacher,Eddie Irvine,28,90,,,,,,1,
1997,7,Canadian Grand Prix,Jordan,Giancarlo Fisichella,Ralf Schumacher,24,14,,,,,,1,
1997,7,Canadian Grand Prix,Jordan,Ralf Schumacher,Giancarlo Fisichella,21,6,,,,,,0,
1997,7,Canadian Grand Prix,McLaren,David Coulthard,Mika Häkkinen,26,47,,,,,,1,
1997,7,Canadian Grand Prix,McLaren,Mika Häkkinen,David Coulthard,28,85,,,,,,0,
1997,7,Canadian Grand Prix,Minardi,Jarno Trulli,Ukyo Katayama,22,5,,,,,,1,
1997,7,Canadian Grand Prix,Minardi,Ukyo Katayama,Jarno Trulli,34,84,,,,,,0,
1997,7,Canadian Grand Prix,Prost,Olivier Panis,Shinji Nakano,30,55,,,,,,1,
1997,7,Canadian Grand Prix,Prost,Shinji Nakano,Olivier Panis,26,6,,,,,,0,
1997,7,Canadian Grand Prix,Sauber,Gianni Morbidelli,Johnny Herbert,29,61,10,5,0.0,2.0,0,0,0
1997,7,Canadian Grand Prix,Sauber,Johnny Herbert,Gianni Morbidelli,32,102,5,10,2.0,0.0,1,1,1
1997,7,Canadian Grand Prix,Stewart,Jan Magnussen,Rubens Barrichello,23,7,,,,,,0,
1997,7,Canadian Grand Prix,Stewart,Rubens Barrichello,Jan Magnussen,25,71,,,,,,1,
1997,7,Canadian Grand Prix,Tyrrell,Jos Verstappen,Mika Salo,25,36,,,,,,1,
1997,7,Canadian Grand Prix,Tyrrell,Mika Salo,Jos Verstappen,30,41,,,,,,0,
1997,7,Canadian Grand Prix,Williams,Heinz-Harald Frentzen,Jacques Villeneuve,30,53,,,,,,0,
1997,7,Canadian Grand Prix,Williams,Jacques Villeneuve,Heinz-Harald Frentzen,26,22,,,,,,1,
1997,8,French Grand Prix,Arrows,Damon Hill,Pedro Diniz,36,73,,,,,,0,
1997,8,French Grand Prix,Arrows,Pedro Diniz,Damon Hill,27,40,,,,,,1,
1997,8,French Grand Prix,Benetton,Alexander Wurz,Jean Alesi,23,1,,,,,,1,
1997,8,French Grand Prix,Benetton,Jean Alesi,Alexander Wurz,33,125,,,,,,0,
1997,8,French Grand Prix,Ferrari,Eddie Irvine,Michael Schumacher,31,55,3,1,4.0,10.0,0,0,0
1997,8,French Grand Prix,Ferrari,Michael Schumacher,Eddie Irvine,28,91,1,3,10.0,4.0,1,1,1
1997,8,French Grand Prix,Jordan,Giancarlo Fisichella,Ralf Schumacher,24,15,9,6,0.0,1.0,0,0,0
1997,8,French Grand Prix,Jordan,Ralf Schumacher,Giancarlo Fisichella,21,7,6,9,1.0,0.0,1,1,1
1997,8,French Grand Prix,McLaren,David Coulthard,Mika Häkkinen,26,48,,,,,,1,
1997,8,French Grand Prix,McLaren,Mika Häkkinen,David Coulthard,28,86,,,,,,0,
1997,8,French Grand Prix,Minardi,Tarso Marques,Ukyo Katayama,21,2,,,,,,0,
1997,8,French Grand Prix,Minardi,Ukyo Katayama,Tarso Marques,34,85,,,,,,1,
1997,8,French Grand Prix,Prost,Jarno Trulli,Shinji Nakano,22,6,,,,,,1,
1997,8,French Grand Prix,Prost,Shinji Nakano,Jarno Trulli,26,7,,,,,,0,
1997,8,French Grand Prix,Sauber,Johnny Herbert,Norberto Fontana,33,103,,,,,,1,
1997,8,French Grand Prix,Sauber,Norberto Fontana,Johnny Herbert,22,0,,,,,,0,
1997,8,French Grand Prix,Stewart,Jan Magnussen,Rubens Barrichello,23,8,,,,,,0,
1997,8,French Grand Prix,Stewart,Rubens Barrichello,Jan Magnussen,25,72,,,,,,1,
1997,8,French Grand Prix,Tyrrell,Jos Verstappen,Mika Salo,25,37,,,,,,1,
1997,8,French Grand Prix,Tyrrell,Mika Salo,Jos Verstappen,30,42,,,,,,0,
1997,8,French Grand Prix,Williams,Heinz-Harald Frentzen,Jacques Villeneuve,30,54,2,4,6.0,3.0,1,1,1
1997,8,French Grand Prix,Williams,Jacques Villeneuve,Heinz-Harald Frentzen,26,23,4,2,3.0,6.0,0,0,0
1997,9,British Grand Prix,Arrows,Damon Hill,Pedro Diniz,36,74,,,,,,1,
1997,9,British Grand Prix,Arrows,Pedro Diniz,Damon Hill,27,41,,,,,,0,
1997,9,British Grand Prix,Benetton,Alexander Wurz,Jean Alesi,23,2,3,2,4.0,6.0,0,1,1
1997,9,British Grand Prix,Benetton,Jean Alesi,Alexander Wurz,33,126,2,3,6.0,4.0,1,0,1
1997,9,British Grand Prix,Ferrari,Eddie Irvine,Michael Schumacher,31,56,,,,,,0,
1997,9,British Grand Prix,Ferrari,Michael Schumacher,Eddie Irvine,28,92,,,,,,1,
1997,9,British Grand Prix,Jordan,Giancarlo Fisichella,Ralf Schumacher,24,16,7,5,0.0,2.0,0,0,0
1997,9,British Grand Prix,Jordan,Ralf Schumacher,Giancarlo Fisichella,22,8,5,7,2.0,0.0,1,1,1
1997,9,British Grand Prix,McLaren,David Coulthard,Mika Häkkinen,26,49,,,,,,0,
1997,9,British Grand Prix,McLaren,Mika Häkkinen,David Coulthard,28,87,,,,,,1,
1997,9,British Grand Prix,Minardi,Tarso Marques,Ukyo Katayama,21,3,,,,,,0,
1997,9,British Grand Prix,Minardi,Ukyo Katayama,Tarso Marques,34,86,,,,,,1,
1997,9,British Grand Prix,Prost,Jarno Trulli,Shinji Nakano,23,7,,,,,,1,
1997,9,British Grand Prix,Prost,Shinji Nakano,Jarno Trulli,26,8,,,,,,0,
1997,9,British Grand Prix,Stewart,Jan Magnussen,Rubens Barrichello,24,9,,,,,,1,
1997,9,British Grand Prix,Stewart,Rubens Barrichello,Jan Magnussen,25,73,,,,,,0,
1997,9,British Grand Prix,Tyrrell,Jos Verstappen,Mika Salo,25,38,,,,,,0,
1997,9,British Grand Prix,Tyrrell,Mika Salo,Jos Verstappen,30,43,,,,,,1,
1997,9,British Grand Prix,Williams,Heinz-Harald Frentzen,Jacques Villeneuve,30,55,,,,,,0,
1997,9,British Grand Prix,Williams,Jacques Villeneuve,Heinz-Harald Frentzen,26,24,,,,,,1,
1997,10,German Grand Prix,Arrows,Damon Hill,Pedro Diniz,36,75,,,,,,1,
1997,10,German Grand Prix,Arrows,Pedro Diniz,Damon Hill,27,42,,,,,,0,
1997,10,German Grand Prix,Benetton,Gerhard Berger,Jean Alesi,37,202,1,6,10.0,1.0,1,1,1
1997,10,German Grand Prix,Benetton,Jean Alesi,Gerhard Berger,33,127,6,1,1.0,10.0,0,0,0
1997,10,German Grand Prix,Ferrari,Eddie Irvine,Michael Schumacher,31,57,,,,,,0,
1997,10,German Grand Prix,Ferrari,Michael Schumacher,Eddie Irvine,28,93,,,,,,1,
1997,10,German Grand Prix,Jordan,Giancarlo Fisichella,Ralf Schumacher,24,17,11,5,0.0,2.0,0,1,0
1997,10,German Grand Prix,Jordan,Ralf Schumacher,Giancarlo Fisichella,22,9,5,11,2.0,0.0,1,0,1
1997,10,German Grand Prix,McLaren,David Coulthard,Mika Häkkinen,26,50,,,,,,0,
1997,10,German Grand Prix,McLaren,Mika Häkkinen,David Coulthard,28,88,,,,,,1,
1997,10,German Grand Prix,Minardi,Tarso Marques,Ukyo Katayama,21,4,,,,,,1,
1997,10,German Grand Prix,Minardi,Ukyo Katayama,Tarso Marques,34,87,,,,,,0,
1997,10,German Grand Prix,Prost,Jarno Trulli,Shinji Nakano,23,8,4,7,3.0,0.0,1,1,1
1997,10,German Grand Prix,Prost,Shinji Nakano,Jarno Trulli,26,9,7,4,0.0,3.0,0,0,0
1997,10,German Grand Prix,Sauber,Johnny Herbert,Norberto Fontana,33,105,,,,,,1,
1997,10,German Grand Prix,Sauber,Norberto Fontana,Johnny Herbert,22,2,,,,,,0,
1997,10,German Grand Prix,Stewart,Jan Magnussen,Rubens Barrichello,24,10,,,,,,0,
1997,10,German Grand Prix,Stewart,Rubens Barrichello,Jan Magnussen,25,74,,,,,,1,
1997,10,German Grand Prix,Tyrrell,Jos Verstappen,Mika Salo,25,39,,,,,,0,
1997,10,German Grand Prix,Tyrrell,Mika Salo,Jos Verstappen,30,44,,,,,,1,
1997,10,German Grand Prix,Williams,Heinz-Harald Frentzen,Jacques Villeneuve,30,56,,,,,,1,
1997,10,German Grand Prix,Williams,Jacques Villeneuve,Heinz-Harald Frentzen,26,25,,,,,,0,
1997,11,Hungarian Grand Prix,Benetton,Gerhard Berger,Jean Alesi,37,203,8,11,0.0,0.0,1,,1
1997,11,Hungarian Grand Prix,Benetton,Jean Alesi,Gerhard Berger,33,128,11,8,0.0,0.0,0,,0
1997,11,Hungarian Grand Prix,Minardi,Tarso Marques,Ukyo Katayama,21,5,12,10,0.0,0.0,0,,0
1997,11,Hungarian Grand Prix,Minardi,Ukyo Katayama,Tarso Marques,34,88,10,12,0.0,0.0,1,,1
1997,11,Hungarian Grand Prix,Prost,Jarno Trulli,Shinji Nakano,23,9,7,6,0.0,1.0,0,,1
1997,11,Hungarian Grand Prix,Prost,Shinji Nakano,Jarno Trulli,26,10,6,7,1.0,0.0,1,,1
1997,12,Belgian Grand Prix,Arrows,Damon Hill,Pedro Diniz,36,77,13,7,0.0,0.0,0,,0
1997,12,Belgian Grand Prix,Arrows,Pedro Diniz,Damon Hill,27,44,7,13,0.0,0.0,1,,1
1997,12,Belgian Grand Prix,Benetton,Gerhard Berger,Jean Alesi,37,204,6,8,1.0,0.0,1,,1
1997,12,Belgian Grand Prix,Benetton,Jean Alesi,Gerhard Berger,33,129,8,6,0.0,1.0,0,,0
1997,12,Belgian Grand Prix,Ferrari,Eddie Irvine,Michael Schumacher,31,59,10,1,0.0,10.0,0,,0
1997,12,Belgian Grand Prix,Ferrari,Michael Schumacher,Eddie Irvine,28,95,1,10,10.0,0.0,1,,1
1997,12,Belgian Grand Prix,Sauber,Gianni Morbidelli,Johnny Herbert,29,63,9,4,0.0,3.0,0,,0
1997,12,Belgian Grand Prix,Sauber,Johnny Herbert,Gianni Morbidelli,33,107,4,9,3.0,0.0,1,,1
1997,12,Belgian Grand Prix,Williams,Heinz-Harald Frentzen,Jacques Villeneuve,30,58,3,5,4.0,2.0,1,,1
1997,12,Belgian Grand Prix,Williams,Jacques Villeneuve,Heinz-Harald Frentzen,26,27,5,3,2.0,4.0,0,,0
1997,13,Italian Grand Prix,Benetton,Gerhard Berger,Jean Alesi,38,205,7,2,0.0,6.0,0,,0
1997,13,Italian Grand Prix,Benetton,Jean Alesi,Gerhard Berger,33,130,2,7,6.0,0.0,1,,1
1997,13,Italian Grand Prix,Ferrari,Eddie Irvine,Michael Schumacher,31,60,8,6,0.0,1.0,0,,0
1997,13,Italian Grand Prix,Ferrari,Michael Schumacher,Eddie Irvine,28,96,6,8,1.0,0.0,1,,1
1997,13,Italian Grand Prix,McLaren,David Coulthard,Mika Häkkinen,26,53,1,9,10.0,0.0,1,,1
1997,13,Italian Grand Prix,McLaren,Mika Häkkinen,David Coulthard,28,91,9,1,0.0,10.0,0,,0
1997,13,Italian Grand Prix,Prost,Jarno Trulli,Shinji Nakano,23,11,10,11,0.0,0.0,1,,1
1997,13,Italian Grand Prix,Prost,Shinji Nakano,Jarno Trulli,26,12,11,10,0.0,0.0,0,,1
1997,13,Italian Grand Prix,Williams,Heinz-Harald Frentzen,Jacques Villeneuve,30,59,3,5,4.0,2.0,1,,1
1997,13,Italian Grand Prix,Williams,Jacques Villeneuve,Heinz-Harald Frentzen,26,28,5,3,2.0,4.0,0,,0
1997,14,Austrian Grand Prix,Arrows,Damon Hill,Pedro Diniz,37,79,7,13,0.0,0.0,1,,1
1997,14,Austrian Grand Prix,Arrows,Pedro Diniz,Damon Hill,27,46,13,7,0.0,0.0,0,,0
1997,14,Austrian Grand Prix,Jordan,Giancarlo Fisichella,Ralf Schumacher,24,21,4,5,3.0,2.0,1,,1
1997,14,Austrian Grand Prix,Jordan,Ralf Schumacher,Giancarlo Fisichella,22,13,5,4,2.0,3.0,0,,1
1997,14,Austrian Grand Prix,Sauber,Gianni Morbidelli,Johnny Herbert,29,65,9,8,0.0,0.0,0,,1
1997,14,Austrian Grand Prix,Sauber,Johnny Herbert,Gianni Morbidelli,33,109,8,9,0.0,0.0,1,,1
1997,14,Austrian Grand Prix,Williams,Heinz-Harald Frentzen,Jacques Villeneuve,30,60,3,1,4.0,10.0,0,,0
1997,14,Austrian Grand Prix,Williams,Jacques Villeneuve,Heinz-Harald Frentzen,26,29,1,3,10.0,4.0,1,,1
1997,15,Luxembourg Grand Prix,Arrows,Damon Hill,Pedro Diniz,37,80,8,5,0.0,2.0,0,,0
1997,15,Luxembourg Grand Prix,Arrows,Pedro Diniz,Damon Hill,27,47,5,8,2.0,0.0,1,,1
1997,15,Luxembourg Grand Prix,Benetton,Gerhard Berger,Jean Alesi,38,207,4,2,3.0,6.0,0,,0
1997,15,Luxembourg Grand Prix,Benetton,Jean Alesi,Gerhard Berger,33,132,2,4,6.0,3.0,1,,1
1997,15,Luxembourg Grand Prix,Sauber,Gianni Morbidelli,Johnny Herbert,29,66,9,7,0.0,0.0,0,,0
1997,15,Luxembourg Grand Prix,Sauber,Johnny Herbert,Gianni Morbidelli,33,110,7,9,0.0,0.0,1,,1
1997,15,Luxembourg Grand Prix,Williams,Heinz-Harald Frentzen,Jacques Villeneuve,30,61,3,1,4.0,10.0,0,,0
1997,15,Luxembourg Grand Prix,Williams,Jacques Villeneuve,Heinz-Harald Frentzen,26,30,1,3,10.0,4.0,1,,1
1997,16,Japanese Grand Prix,Arrows,Damon Hill,Pedro Diniz,37,81,11,12,0.0,0.0,1,,1
1997,16,Japanese Grand Prix,Arrows,Pedro Diniz,Damon Hill,27,48,12,11,0.0,0.0,0,,1
1997,16,Japanese Grand Prix,Benetton,Gerhard Berger,Jean Alesi,38,208,8,5,0.0,2.0,0,,0
1997,16,Japanese Grand Prix,Benetton,Jean Alesi,Gerhard Berger,33,133,5,8,2.0,0.0,1,,1
1997,16,Japanese Grand Prix,Ferrari,Eddie Irvine,Michael Schumacher,31,63,3,1,4.0,10.0,0,,0
1997,16,Japanese Grand Prix,Ferrari,Michael Schumacher,Eddie Irvine,28,99,1,3,10.0,4.0,1,,1
1997,16,Japanese Grand Prix,Jordan,Giancarlo Fisichella,Ralf Schumacher,24,23,7,9,0.0,0.0,1,,1
1997,16,Japanese Grand Prix,Jordan,Ralf Schumacher,Giancarlo Fisichella,22,15,9,7,0.0,0.0,0,,0
1997,17,European Grand Prix,Benetton,Gerhard Berger,Jean Alesi,38,209,4,13,3.0,0.0,1,,1
1997,17,European Grand Prix,Benetton,Jean Alesi,Gerhard Berger,33,134,13,4,0.0,3.0,0,,0
1997,17,European Grand Prix,McLaren,David Coulthard,Mika Häkkinen,26,57,2,1,6.0,10.0,0,,1
1997,17,European Grand Prix,McLaren,Mika Häkkinen,David Coulthard,29,95,1,2,10.0,6.0,1,,1
1997,17,European Grand Prix,Minardi,Tarso Marques,Ukyo Katayama,21,11,15,17,0.0,0.0,1,,1
1997,17,European Grand Prix,Minardi,Ukyo Katayama,Tarso Marques,34,94,17,15,0.0,0.0,0,,0
1997,17,European Grand Prix,Prost,Olivier Panis,Shinji Nakano,31,58,7,10,0.0,0.0,1,,1
1997,17,European Grand Prix,Prost,Shinji Nakano,Olivier Panis,26,16,10,7,0.0,0.0,0,,0
1997,17,European Grand Prix,Sauber,Johnny Herbert,Norberto Fontana,33,112,8,14,0.0,0.0,1,,1
1997,17,European Grand Prix,Sauber,Norberto Fontana,Johnny Herbert,22,3,14,8,0.0,0.0,0,,0
1997,17,European Grand Prix,Tyrrell,Jos Verstappen,Mika Salo,25,46,16,12,0.0,0.0,0,,0
1997,17,European Grand Prix,Tyrrell,Mika Salo,Jos Verstappen,30,51,12,16,0.0,0.0,1,,1
1997,17,European Grand Prix,Williams,Heinz-Harald Frentzen,Jacques Villeneuve,30,63,6,3,1.0,4.0,0,,0
1997,17,European Grand Prix,Williams,Jacques Villeneuve,Heinz-Harald Frentzen,26,32,3,6,4.0,1.0,1,,1
1998,1,Australian Grand Prix,Arrows,Mika Salo,Pedro Diniz,31,52,,,,,,1,
1998,1,Australian Grand Prix,Arrows,Pedro Diniz,Mika Salo,27,50,,,,,,0,
1998,1,Australian Grand Prix,Benetton,Alexander Wurz,Giancarlo Fisichella,24,3,,,,,,0,
1998,1,Australian Grand Prix,Benetton,Giancarlo Fisichella,Alexander Wurz,25,25,,,,,,1,
1998,1,Australian Grand Prix,Ferrari,Eddie Irvine,Michael Schumacher,32,65,,,,,,0,
1998,1,Australian Grand Prix,Ferrari,Michael Schumacher,Eddie Irvine,29,101,,,,,,1,
1998,1,Australian Grand Prix,Jordan,Damon Hill,Ralf Schumacher,37,83,,,,,,0,
1998,1,Australian Grand Prix,Jordan,Ralf Schumacher,Damon Hill,22,17,,,,,,1,
1998,1,Australian Grand Prix,McLaren,David Coulthard,Mika Häkkinen,26,58,2,1,6.0,10.0,0,0,1
1998,1,Australian Grand Prix,McLaren,Mika Häkkinen,David Coulthard,29,96,1,2,10.0,6.0,1,1,1
1998,1,Australian Grand Prix,Minardi,Esteban Tuero,Shinji Nakano,19,0,,,,,,1,
1998,1,Australian Grand Prix,Minardi,Shinji Nakano,Esteban Tuero,26,17,,,,,,0,
1998,1,Australian Grand Prix,Prost,Jarno Trulli,Olivier Panis,23,13,,,,,,1,
1998,1,Australian Grand Prix,Prost,Olivier Panis,Jarno Trulli,31,59,,,,,,0,
1998,1,Australian Grand Prix,Sauber,Jean Alesi,Johnny Herbert,33,135,,,,,,0,
1998,1,Australian Grand Prix,Sauber,Johnny Herbert,Jean Alesi,33,113,,,,,,1,
1998,1,Australian Grand Prix,Stewart,Jan Magnussen,Rubens Barrichello,24,18,,,,,,0,
1998,1,Australian Grand Prix,Stewart,Rubens Barrichello,Jan Magnussen,25,82,,,,,,1,
1998,1,Australian Grand Prix,Tyrrell,Ricardo Rosset,Toranosuke Takagi,29,16,,,,,,0,
1998,1,Australian Grand Prix,Tyrrell,Toranosuke Takagi,Ricardo Rosset,24,0,,,,,,1,
1998,1,Australian Grand Prix,Williams,Heinz-Harald Frentzen,Jacques Villeneuve,30,64,3,5,4.0,2.0,1,0,1
1998,1,Australian Grand Prix,Williams,Jacques Villeneuve,Heinz-Harald Frentzen,26,33,5,3,2.0,4.0,0,1,0
1998,2,Brazilian Grand Prix,Arrows,Mika Salo,Pedro Diniz,31,53,,,,,,1,
1998,2,Brazilian Grand Prix,Arrows,Pedro Diniz,Mika Salo,27,51,,,,,,0,
1998,2,Brazilian Grand Prix,Benetton,Alexander Wurz,Giancarlo Fisichella,24,4,4,6,3.0,1.0,1,1,1
1998,2,Brazilian Grand Prix,Benetton,Giancarlo Fisichella,Alexander Wurz,25,26,6,4,1.0,3.0,0,0,0
1998,2,Brazilian Grand Prix,Ferrari,Eddie Irvine,Michael Schumacher,32,66,8,3,0.0,4.0,0,0,0
1998,2,Brazilian Grand Prix,Ferrari,Michael Schumacher,Eddie Irvine,29,102,3,8,4.0,0.0,1,1,1
1998,2,Brazilian Grand Prix,Jordan,Damon Hill,Ralf Schumacher,37,84,,,,,,0,
1998,2,Brazilian Grand Prix,Jordan,Ralf Schumacher,Damon Hill,22,18,,,,,,1,
1998,2,Brazilian Grand Prix,McLaren,David Coulthard,Mika Häkkinen,27,59,2,1,6.0,10.0,0,0,1
1998,2,Brazilian Grand Prix,McLaren,Mika Häkkinen,David Coulthard,29,97,1,2,10.0,6.0,1,1,1
1998,2,Brazilian Grand Prix,Minardi,Esteban Tuero,Shinji Nakano,19,1,,,,,,0,
1998,2,Brazilian Grand Prix,Minardi,Shinji Nakano,Esteban Tuero,26,18,,,,,,1,
1998,2,Brazilian Grand Prix,Prost,Jarno Trulli,Olivier Panis,23,14,,,,,,0,
1998,2,Brazilian Grand Prix,Prost,Olivier Panis,Jarno Trulli,31,60,,,,,,1,
1998,2,Brazilian Grand Prix,Sauber,Jean Alesi,Johnny Herbert,33,136,,,,,,0,
1998,2,Brazilian Grand Prix,Sauber,Johnny Herbert,Jean Alesi,33,114,,,,,,1,
1998,2,Brazilian Grand Prix,Stewart,Jan Magnussen,Rubens Barrichello,24,19,,,,,,0,
1998,2,Brazilian Grand Prix,Stewart,Rubens Barrichello,Jan Magnussen,25,83,,,,,,1,
1998,2,Brazilian Grand Prix,Tyrrell,Ricardo Rosset,Toranosuke Takagi,29,17,,,,,,0,
1998,2,Brazilian Grand Prix,Tyrrell,Toranosuke Takagi,Ricardo Rosset,24,1,,,,,,1,
1998,2,Brazilian Grand Prix,Williams,Heinz-Harald Frentzen,Jacques Villeneuve,30,65,5,7,2.0,0.0,1,1,1
1998,2,Brazilian Grand Prix,Williams,Jacques Villeneuve,Heinz-Harald Frentzen,26,34,7,5,0.0,2.0,0,0,0
1998,3,Argentine Grand Prix,Arrows,Mika Salo,Pedro Diniz,31,54,,,,,,1,
1998,3,Argentine Grand Prix,Arrows,Pedro Diniz,Mika Salo,27,52,,,,,,0,
1998,3,Argentine Grand Prix,Benetton,Alexander Wurz,Giancarlo Fisichella,24,5,4,7,3.0,0.0,1,1,1
1998,3,Argentine Grand Prix,Benetton,Giancarlo Fisichella,Alexander Wurz,25,27,7,4,0.0,3.0,0,0,0
1998,3,Argentine Grand Prix,Ferrari,Eddie Irvine,Michael Schumacher,32,67,3,1,4.0,10.0,0,0,0
1998,3,Argentine Grand Prix,Ferrari,Michael Schumacher,Eddie Irvine,29,103,1,3,10.0,4.0,1,1,1
1998,3,Argentine Grand Prix,Jordan,Damon Hill,Ralf Schumacher,37,85,,,,,,0,
1998,3,Argentine Grand Prix,Jordan,Ralf Schumacher,Damon Hill,22,19,,,,,,1,
1998,3,Argentine Grand Prix,McLaren,David Coulthard,Mika Häkkinen,27,60,6,2,1.0,6.0,0,1,0
1998,3,Argentine Grand Prix,McLaren,Mika Häkkinen,David Coulthard,29,98,2,6,6.0,1.0,1,0,1
1998,3,Argentine Grand Prix,Minardi,Esteban Tuero,Shinji Nakano,19,2,,,,,,0,
1998,3,Argentine Grand Prix,Minardi,Shinji Nakano,Esteban Tuero,27,19,,,,,,1,
1998,3,Argentine Grand Prix,Prost,Jarno Trulli,Olivier Panis,23,15,,,,,,0,
1998,3,Argentine Grand Prix,Prost,Olivier Panis,Jarno Trulli,31,61,,,,,,1,
1998,3,Argentine Grand Prix,Sauber,Jean Alesi,Johnny Herbert,33,137,,,,,,1,
1998,3,Argentine Grand Prix,Sauber,Johnny Herbert,Jean Alesi,33,115,,,,,,0,
1998,3,Argentine Grand Prix,Stewart,Jan Magnussen,Rubens Barrichello,24,20,,,,,,0,
1998,3,Argentine Grand Prix,Stewart,Rubens Barrichello,Jan Magnussen,25,84,,,,,,1,
1998,3,Argentine Grand Prix,Tyrrell,Ricardo Rosset,Toranosuke Takagi,29,18,14,12,0.0,0.0,0,0,0
1998,3,Argentine Grand Prix,Tyrrell,Toranosuke Takagi,Ricardo Rosset,24,2,12,14,0.0,0.0,1,1,1
1998,3,Argentine Grand Prix,Williams,Heinz-Harald Frentzen,Jacques Villeneuve,30,66,,,,,,1,
1998,3,Argentine Grand Prix,Williams,Jacques Villeneuve,Heinz-Harald Frentzen,27,35,,,,,,0,
1998,4,San Marino Grand Prix,Ferrari,Eddie Irvine,Michael Schumacher,32,68,3,2,4.0,6.0,0,,1
1998,4,San Marino Grand Prix,Ferrari,Michael Schumacher,Eddie Irvine,29,104,2,3,6.0,4.0,1,,1
1998,4,San Marino Grand Prix,Williams,Heinz-Harald Frentzen,Jacques Villeneuve,30,67,5,4,2.0,3.0,0,,1
1998,4,San Marino Grand Prix,Williams,Jacques Villeneuve,Heinz-Harald Frentzen,27,36,4,5,3.0,2.0,1,,1
1998,5,Spanish Grand Prix,McLaren,David Coulthard,Mika Häkkinen,27,62,2,1,6.0,10.0,0,,1
1998,5,Spanish Grand Prix,McLaren,Mika Häkkinen,David Coulthard,29,100,1,2,10.0,6.0,1,,1
1998,5,Spanish Grand Prix,Minardi,Esteban Tuero,Shinji Nakano,20,4,15,14,0.0,0.0,0,,1
1998,5,Spanish Grand Prix,Minardi,Shinji Nakano,Esteban Tuero,27,21,14,15,0.0,0.0,1,,1
1998,5,Spanish Grand Prix,Prost,Jarno Trulli,Olivier Panis,23,17,9,16,0.0,0.0,1,,1
1998,5,Spanish Grand Prix,Prost,Olivier Panis,Jarno Trulli,31,63,16,9,0.0,0.0,0,,0
1998,5,Spanish Grand Prix,Sauber,Jean Alesi,Johnny Herbert,33,139,10,7,0.0,0.0,0,,0
1998,5,Spanish Grand Prix,Sauber,Johnny Herbert,Jean Alesi,33,117,7,10,0.0,0.0,1,,1
1998,5,Spanish Grand Prix,Stewart,Jan Magnussen,Rubens Barrichello,24,22,12,5,0.0,2.0,0,,0
1998,5,Spanish Grand Prix,Stewart,Rubens Barrichello,Jan Magnussen,25,86,5,12,2.0,0.0,1,,1
1998,5,Spanish Grand Prix,Williams,Heinz-Harald Frentzen,Jacques Villeneuve,30,68,8,6,0.0,1.0,0,,0
1998,5,Spanish Grand Prix,Williams,Jacques Villeneuve,Heinz-Harald Frentzen,27,37,6,8,1.0,0.0,1,,1
1998,6,Monaco Grand Prix,Arrows,Mika Salo,Pedro Diniz,31,57,4,6,3.0,1.0,1,,1
1998,6,Monaco Grand Prix,Arrows,Pedro Diniz,Mika Salo,28,55,6,4,1.0,3.0,0,,0
1998,6,Monaco Grand Prix,Ferrari,Eddie Irvine,Michael Schumacher,32,70,3,10,4.0,0.0,1,,1
1998,6,Monaco Grand Prix,Ferrari,Michael Schumacher,Eddie Irvine,29,106,10,3,0.0,4.0,0,,0
1998,7,Canadian Grand Prix,Benetton,Alexander Wurz,Giancarlo Fisichella,24,9,4,2,3.0,6.0,0,,0
1998,7,Canadian Grand Prix,Benetton,Giancarlo Fisichella,Alexander Wurz,25,31,2,4,6.0,3.0,1,,1
1998,7,Canadian Grand Prix,Ferrari,Eddie Irvine,Michael Schumacher,32,71,3,1,4.0,10.0,0,,0
1998,7,Canadian Grand Prix,Ferrari,Michael Schumacher,Eddie Irvine,29,107,1,3,10.0,4.0,1,,1
1998,7,Canadian Grand Prix,Stewart,Jan Magnussen,Rubens Barrichello,24,24,6,5,1.0,2.0,0,,1
1998,7,Canadian Grand Prix,Stewart,Rubens Barrichello,Jan Magnussen,26,88,5,6,2.0,1.0,1,,1
1998,8,French Grand Prix,Arrows,Mika Salo,Pedro Diniz,31,59,13,14,0.0,0.0,1,,1
1998,8,French Grand Prix,Arrows,Pedro Diniz,Mika Salo,28,57,14,13,0.0,0.0,0,,1
1998,8,French Grand Prix,Benetton,Alexander Wurz,Giancarlo Fisichella,24,10,5,9,2.0,0.0,1,,1
1998,8,French Grand Prix,Benetton,Giancarlo Fisichella,Alexander Wurz,25,32,9,5,0.0,2.0,0,,0
1998,8,French Grand Prix,Ferrari,Eddie Irvine,Michael Schumacher,32,72,2,1,6.0,10.0,0,,1
1998,8,French Grand Prix,Ferrari,Michael Schumacher,Eddie Irvine,29,108,1,2,10.0,6.0,1,,1
1998,8,French Grand Prix,McLaren,David Coulthard,Mika Häkkinen,27,65,6,3,1.0,4.0,0,,0
1998,8,French Grand Prix,McLaren,Mika Häkkinen,David Coulthard,29,103,3,6,4.0,1.0,1,,1
1998,8,French Grand Prix,Sauber,Jean Alesi,Johnny Herbert,34,142,7,8,0.0,0.0,1,,1
1998,8,French Grand Prix,Sauber,Johnny Herbert,Jean Alesi,34,120,8,7,0.0,0.0,0,,1
1998,8,French Grand Prix,Stewart,Jos Verstappen,Rubens Barrichello,26,47,12,10,0.0,0.0,0,,0
1998,8,French Grand Prix,Stewart,Rubens Barrichello,Jos Verstappen,26,89,10,12,0.0,0.0,1,,1
1998,9,British Grand Prix,Arrows,Mika Salo,Pedro Diniz,31,60,,,,,,0,
1998,9,British Grand Prix,Arrows,Pedro Diniz,Mika Salo,28,58,,,,,,1,
1998,9,British Grand Prix,Benetton,Alexander Wurz,Giancarlo Fisichella,24,11,4,5,3.0,2.0,1,0,1
1998,9,British Grand Prix,Benetton,Giancarlo Fisichella,Alexander Wurz,25,33,5,4,2.0,3.0,0,1,1
1998,9,British Grand Prix,Ferrari,Eddie Irvine,Michael Schumacher,32,73,3,1,4.0,10.0,0,0,0
1998,9,British Grand Prix,Ferrari,Michael Schumacher,Eddie Irvine,29,109,1,3,10.0,4.0,1,1,1
1998,9,British Grand Prix,McLaren,David Coulthard,Mika Häkkinen,27,66,,,,,,0,
1998,9,British Grand Prix,McLaren,Mika Häkkinen,David Coulthard,29,104,,,,,,1,
1998,9,British Grand Prix,Minardi,Esteban Tuero,Shinji Nakano,20,8,,,,,,1,
1998,9,British Grand Prix,Minardi,Shinji Nakano,Esteban Tuero,27,25,,,,,,0,
1998,9,British Grand Prix,Sauber,Jean Alesi,Johnny Herbert,34,143,,,,,,1,
1998,9,British Grand Prix,Sauber,Johnny Herbert,Jean Alesi,34,121,,,,,,0,
1998,9,British Grand Prix,Stewart,Jos Verstappen,Rubens Barrichello,26,48,,,,,,1,
1998,9,British Grand Prix,Stewart,Rubens Barrichello,Jos Verstappen,26,90,,,,,,0,
1998,9,British Grand Prix,Tyrrell,Ricardo Rosset,Toranosuke Takagi,29,22,,,,,,0,
1998,9,British Grand Prix,Tyrrell,Toranosuke Takagi,Ricardo Rosset,24,8,,,,,,1,
1998,9,British Grand Prix,Williams,Heinz-Harald Frentzen,Jacques Villeneuve,31,72,,,,,,0,
1998,9,British Grand Prix,Williams,Jacques Villeneuve,Heinz-Harald Frentzen,27,41,,,,,,1,
1998,10,Austrian Grand Prix,Arrows,Mika Salo,Pedro Diniz,31,61,,,,,,1,
1998,10,Austrian Grand Prix,Arrows,Pedro Diniz,Mika Salo,28,59,,,,,,0,
1998,10,Austrian Grand Prix,Benetton,Alexander Wurz,Giancarlo Fisichella,24,12,,,,,,0,
1998,10,Austrian Grand Prix,Benetton,Giancarlo Fisichella,Alexander Wurz,25,34,,,,,,1,
1998,10,Austrian Grand Prix,Ferrari,Eddie Irvine,Michael Schumacher,32,74,4,3,3.0,4.0,0,0,1
1998,10,Austrian Grand Prix,Ferrari,Michael Schumacher,Eddie Irvine,29,110,3,4,4.0,3.0,1,1,1
1998,10,Austrian Grand Prix,Jordan,Damon Hill,Ralf Schumacher,37,92,7,5,0.0,2.0,0,0,0
1998,10,Austrian Grand Prix,Jordan,Ralf Schumacher,Damon Hill,23,26,5,7,2.0,0.0,1,1,1
1998,10,Austrian Grand Prix,McLaren,David Coulthard,Mika Häkkinen,27,67,2,1,6.0,10.0,0,0,1
1998,10,Austrian Grand Prix,McLaren,Mika Häkkinen,David Coulthard,29,105,1,2,10.0,6.0,1,1,1
1998,10,Austrian Grand Prix,Minardi,Esteban Tuero,Shinji Nakano,20,9,,,,,,1,
1998,10,Austrian Grand Prix,Minardi,Shinji Nakano,Esteban Tuero,27,26,,,,,,0,
1998,10,Austrian Grand Prix,Prost,Jarno Trulli,Olivier Panis,24,22,,,,,,0,
1998,10,Austrian Grand Prix,Prost,Olivier Panis,Jarno Trulli,31,68,,,,,,1,
1998,10,Austrian Grand Prix,Sauber,Jean Alesi,Johnny Herbert,34,144,,,,,,1,
1998,10,Austrian Grand Prix,Sauber,Johnny Herbert,Jean Alesi,34,122,,,,,,0,
1998,10,Austrian Grand Prix,Stewart,Jos Verstappen,Rubens Barrichello,26,49,,,,,,0,
1998,10,Austrian Grand Prix,Stewart,Rubens Barrichello,Jos Verstappen,26,91,,,,,,1,
1998,10,Austrian Grand Prix,Tyrrell,Ricardo Rosset,Toranosuke Takagi,29,23,,,,,,0,
1998,10,Austrian Grand Prix,Tyrrell,Toranosuke Takagi,Ricardo Rosset,24,9,,,,,,1,
1998,10,Austrian Grand Prix,Williams,Heinz-Harald Frentzen,Jacques Villeneuve,31,73,,,,,,1,
1998,10,Austrian Grand Prix,Williams,Jacques Villeneuve,Heinz-Harald Frentzen,27,42,,,,,,0,
1998,11,German Grand Prix,Arrows,Mika Salo,Pedro Diniz,31,62,,,,,,1,
1998,11,German Grand Prix,Arrows,Pedro Diniz,Mika Salo,28,60,,,,,,0,
1998,11,German Grand Prix,Benetton,Alexander Wurz,Giancarlo Fisichella,24,13,11,7,0.0,0.0,0,1,0
1998,11,German Grand Prix,Benetton,Giancarlo Fisichella,Alexander Wurz,25,35,7,11,0.0,0.0,1,0,1
1998,11,German Grand Prix,Ferrari,Eddie Irvine,Michael Schumacher,32,75,8,5,0.0,2.0,0,1,0
1998,11,German Grand Prix,Ferrari,Michael Schumacher,Eddie Irvine,29,111,5,8,2.0,0.0,1,0,1
1998,11,German Grand Prix,Jordan,Damon Hill,Ralf Schumacher,37,93,4,6,3.0,1.0,1,0,1
1998,11,German Grand Prix,Jordan,Ralf Schumacher,Damon Hill,23,27,6,4,1.0,3.0,0,1,0
1998,11,German Grand Prix,McLaren,David Coulthard,Mika Häkkinen,27,68,2,1,6.0,10.0,0,0,1
1998,11,German Grand Prix,McLaren,Mika Häkkinen,David Coulthard,29,106,1,2,10.0,6.0,1,1,1
1998,11,German Grand Prix,Minardi,Esteban Tuero,Shinji Nakano,20,10,,,,,,0,
1998,11,German Grand Prix,Minardi,Shinji Nakano,Esteban Tuero,27,27,,,,,,1,
1998,11,German Grand Prix,Prost,Jarno Trulli,Olivier Panis,24,23,12,15,0.0,0.0,1,1,1
1998,11,German Grand Prix,Prost,Olivier Panis,Jarno Trulli,31,69,15,12,0.0,0.0,0,0,0
1998,11,German Grand Prix,Sauber,Jean Alesi,Johnny Herbert,34,145,,,,,,1,
1998,11,German Grand Prix,Sauber,Johnny Herbert,Jean Alesi,34,123,,,,,,0,
1998,11,German Grand Prix,Stewart,Jos Verstappen,Rubens Barrichello,26,50,,,,,,0,
1998,11,German Grand Prix,Stewart,Rubens Barrichello,Jos Verstappen,26,92,,,,,,1,
1998,11,German Grand Prix,Williams,Heinz-Harald Frentzen,Jacques Villeneuve,31,74,9,3,0.0,4.0,0,0,0
1998,11,German Grand Prix,Williams,Jacques Villeneuve,Heinz-Harald Frentzen,27,43,3,9,4.0,0.0,1,1,1
1998,12,Hungarian Grand Prix,Jordan,Damon Hill,Ralf Schumacher,37,94,4,9,3.0,0.0,1,,1
1998,12,Hungarian Grand Prix,Jordan,Ralf Schumacher,Damon Hill,23,28,9,4,0.0,3.0,0,,0
1998,12,Hungarian Grand Prix,McLaren,David Coulthard,Mika Häkkinen,27,69,2,6,6.0,1.0,1,,1
1998,12,Hungarian Grand Prix,McLaren,Mika Häkkinen,David Coulthard,29,107,6,2,1.0,6.0,0,,0
1998,12,Hungarian Grand Prix,Sauber,Jean Alesi,Johnny Herbert,34,146,7,10,0.0,0.0,1,,1
1998,12,Hungarian Grand Prix,Sauber,Johnny Herbert,Jean Alesi,34,124,10,7,0.0,0.0,0,,0
1998,12,Hungarian Grand Prix,Williams,Heinz-Harald Frentzen,Jacques Villeneuve,31,75,5,3,2.0,4.0,0,,0
1998,12,Hungarian Grand Prix,Williams,Jacques Villeneuve,Heinz-Harald Frentzen,27,44,3,5,4.0,2.0,1,,1
1998,13,Belgian Grand Prix,Arrows,Mika Salo,Pedro Diniz,31,64,,,,,,0,
1998,13,Belgian Grand Prix,Arrows,Pedro Diniz,Mika Salo,28,62,,,,,,1,
1998,13,Belgian Grand Prix,Benetton,Alexander Wurz,Giancarlo Fisichella,24,15,,,,,,0,
1998,13,Belgian Grand Prix,Benetton,Giancarlo Fisichella,Alexander Wurz,25,37,,,,,,1,
1998,13,Belgian Grand Prix,Ferrari,Eddie Irvine,Michael Schumacher,32,77,,,,,,0,
1998,13,Belgian Grand Prix,Ferrari,Michael Schumacher,Eddie Irvine,29,113,,,,,,1,
1998,13,Belgian Grand Prix,Jordan,Damon Hill,Ralf Schumacher,37,95,1,2,10.0,6.0,1,1,1
1998,13,Belgian Grand Prix,Jordan,Ralf Schumacher,Damon Hill,23,29,2,1,6.0,10.0,0,0,1
1998,13,Belgian Grand Prix,McLaren,David Coulthard,Mika Häkkinen,27,70,,,,,,0,
1998,13,Belgian Grand Prix,McLaren,Mika Häkkinen,David Coulthard,29,108,,,,,,1,
1998,13,Belgian Grand Prix,Minardi,Esteban Tuero,Shinji Nakano,20,12,,,,,,0,
1998,13,Belgian Grand Prix,Minardi,Shinji Nakano,Esteban Tuero,27,29,,,,,,1,
1998,13,Belgian Grand Prix,Prost,Jarno Trulli,Olivier Panis,24,25,,,,,,1,
1998,13,Belgian Grand Prix,Prost,Olivier Panis,Jarno Trulli,31,71,,,,,,0,
1998,13,Belgian Grand Prix,Sauber,Jean Alesi,Johnny Herbert,34,147,,,,,,1,
1998,13,Belgian Grand Prix,Sauber,Johnny Herbert,Jean Alesi,34,125,,,,,,0,
1998,13,Belgian Grand Prix,Stewart,Jos Verstappen,Rubens Barrichello,26,52,,,,,,0,
1998,13,Belgian Grand Prix,Stewart,Rubens Barrichello,Jos Verstappen,26,94,,,,,,1,
1998,13,Belgian Grand Prix,Tyrrell,Ricardo Rosset,Toranosuke Takagi,30,24,,,,,,0,
1998,13,Belgian Grand Prix,Tyrrell,Toranosuke Takagi,Ricardo Rosset,24,12,,,,,,1,
1998,13,Belgian Grand Prix,Williams,Heinz-Harald Frentzen,Jacques Villeneuve,31,76,,,,,,0,
1998,13,Belgian Grand Prix,Williams,Jacques Villeneuve,Heinz-Harald Frentzen,27,45,,,,,,1,
1998,14,Italian Grand Prix,Ferrari,Eddie Irvine,Michael Schumacher,32,78,2,1,6.0,10.0,0,,1
1998,14,Italian Grand Prix,Ferrari,Michael Schumacher,Eddie Irvine,29,114,1,2,10.0,6.0,1,,1
1998,14,Italian Grand Prix,Jordan,Damon Hill,Ralf Schumacher,37,96,6,3,1.0,4.0,0,,0
1998,14,Italian Grand Prix,Jordan,Ralf Schumacher,Damon Hill,23,30,3,6,4.0,1.0,1,,1
1998,14,Italian Grand Prix,Tyrrell,Ricardo Rosset,Toranosuke Takagi,30,24,12,9,0.0,0.0,0,,0
1998,14,Italian Grand Prix,Tyrrell,Toranosuke Takagi,Ricardo Rosset,24,13,9,12,0.0,0.0,1,,1
1998,15,Luxembourg Grand Prix,Benetton,Alexander Wurz,Giancarlo Fisichella,24,17,7,6,0.0,1.0,0,,1
1998,15,Luxembourg Grand Prix,Benetton,Giancarlo Fisichella,Alexander Wurz,25,39,6,7,1.0,0.0,1,,1
1998,15,Luxembourg Grand Prix,Ferrari,Eddie Irvine,Michael Schumacher,32,79,4,2,3.0,6.0,0,,0
1998,15,Luxembourg Grand Prix,Ferrari,Michael Schumacher,Eddie Irvine,29,115,2,4,6.0,3.0,1,,1
1998,15,Luxembourg Grand Prix,McLaren,David Coulthard,Mika Häkkinen,27,72,3,1,4.0,10.0,0,,0
1998,15,Luxembourg Grand Prix,McLaren,Mika Häkkinen,David Coulthard,29,110,1,3,10.0,4.0,1,,1
1998,15,Luxembourg Grand Prix,Stewart,Jos Verstappen,Rubens Barrichello,26,54,13,11,0.0,0.0,0,,0
1998,15,Luxembourg Grand Prix,Stewart,Rubens Barrichello,Jos Verstappen,26,95,11,13,0.0,0.0,1,,1
1998,15,Luxembourg Grand Prix,Williams,Heinz-Harald Frentzen,Jacques Villeneuve,31,78,5,8,2.0,0.0,1,,1
1998,15,Luxembourg Grand Prix,Williams,Jacques Villeneuve,Heinz-Harald Frentzen,27,47,8,5,0.0,2.0,0,,0
1998,16,Japanese Grand Prix,Benetton,Alexander Wurz,Giancarlo Fisichella,24,18,9,8,0.0,0.0,0,,1
1998,16,Japanese Grand Prix,Benetton,Giancarlo Fisichella,Alexander Wurz,25,40,8,9,0.0,0.0,1,,1
1998,16,Japanese Grand Prix,McLaren,David Coulthard,Mika Häkkinen,27,73,3,1,4.0,10.0,0,,0
1998,16,Japanese Grand Prix,McLaren,Mika Häkkinen,David Coulthard,30,111,1,3,10.0,4.0,1,,1
1998,16,Japanese Grand Prix,Prost,Jarno Trulli,Olivier Panis,24,28,12,11,0.0,0.0,0,,1
1998,16,Japanese Grand Prix,Prost,Olivier Panis,Jarno Trulli,32,73,11,12,0.0,0.0,1,,1
1998,16,Japanese Grand Prix,Sauber,Jean Alesi,Johnny Herbert,34,150,7,10,0.0,0.0,1,,1
1998,16,Japanese Grand Prix,Sauber,Johnny Herbert,Jean Alesi,34,128,10,7,0.0,0.0,0,,0
1998,16,Japanese Grand Prix,Williams,Heinz-Harald Frentzen,Jacques Villeneuve,31,79,5,6,2.0,1.0,1,,1
1998,16,Japanese Grand Prix,Williams,Jacques Villeneuve,Heinz-Harald Frentzen,27,48,6,5,1.0,2.0,0,,1
1999,1,Australian Grand Prix,Arrows,Pedro de la Rosa,Toranosuke Takagi,28,0,6,7,1.0,0.0,1,0,1
1999,1,Australian Grand Prix,Arrows,Toranosuke Takagi,Pedro de la Rosa,25,16,7,6,0.0,1.0,0,1,1
1999,1,Australian Grand Prix,BAR,Jacques Villeneuve,Ricardo Zonta,27,49,,,,,,1,
1999,1,Australian Grand Prix,BAR,Ricardo Zonta,Jacques Villeneuve,22,0,,,,,,0,
1999,1,Australian Grand Prix,Benetton,Alexander Wurz,Giancarlo Fisichella,25,19,,,,,,0,
1999,1,Australian Grand Prix,Benetton,Giancarlo Fisichella,Alexander Wurz,26,41,,,,,,1,
1999,1,Australian Grand Prix,Ferrari,Eddie Irvine,Michael Schumacher,33,81,1,8,10.0,0.0,1,0,1
1999,1,Australian Grand Prix,Ferrari,Michael Schumacher,Eddie Irvine,30,117,8,1,0.0,10.0,0,1,0
1999,1,Australian Grand Prix,Jordan,Damon Hill,Heinz-Harald Frentzen,38,99,,,,,,0,
1999,1,Australian Grand Prix,Jordan,Heinz-Harald Frentzen,Damon Hill,31,80,,,,,,1,
1999,1,Australian Grand Prix,McLaren,David Coulthard,Mika Häkkinen,27,74,,,,,,0,
1999,1,Australian Grand Prix,McLaren,Mika Häkkinen,David Coulthard,30,112,,,,,,1,
1999,1,Australian Grand Prix,Minardi,Luca Badoer,Marc Gené,28,34,,,,,,1,
1999,1,Australian Grand Prix,Minardi,Marc Gené,Luca Badoer,24,0,,,,,,0,
1999,1,Australian Grand Prix,Prost,Jarno Trulli,Olivier Panis,24,29,,,,,,1,
1999,1,Australian Grand Prix,Prost,Olivier Panis,Jarno Trulli,32,74,,,,,,0,
1999,1,Australian Grand Prix,Sauber,Jean Alesi,Pedro Diniz,34,151,,,,,,0,
1999,1,Australian Grand Prix,Sauber,Pedro Diniz,Jean Alesi,28,66,,,,,,1,
1999,1,Australian Grand Prix,Stewart,Johnny Herbert,Rubens Barrichello,34,129,,,,,,0,
1999,1,Australian Grand Prix,Stewart,Rubens Barrichello,Johnny Herbert,26,97,,,,,,1,
1999,1,Australian Grand Prix,Williams,Alessandro Zanardi,Ralf Schumacher,32,25,,,,,,0,
1999,1,Australian Grand Prix,Williams,Ralf Schumacher,Alessandro Zanardi,23,33,,,,,,1,
1999,2,Brazilian Grand Prix,Arrows,Pedro de la Rosa,Toranosuke Takagi,28,1,,,,,,1,
1999,2,Brazilian Grand Prix,Arrows,Toranosuke Takagi,Pedro de la Rosa,25,17,,,,,,0,
1999,2,Brazilian Grand Prix,Benetton,Alexander Wurz,Giancarlo Fisichella,25,20,,,,,,0,
1999,2,Brazilian Grand Prix,Benetton,Giancarlo Fisichella,Alexander Wurz,26,42,,,,,,1,
1999,2,Brazilian Grand Prix,Ferrari,Eddie Irvine,Michael Schumacher,33,82,5,2,2.0,6.0,0,0,0
1999,2,Brazilian Grand Prix,Ferrari,Michael Schumacher,Eddie Irvine,30,118,2,5,6.0,2.0,1,1,1
1999,2,Brazilian Grand Prix,Jordan,Damon Hill,Heinz-Harald Frentzen,38,100,,,,,,1,
1999,2,Brazilian Grand Prix,Jordan,Heinz-Harald Frentzen,Damon Hill,31,81,,,,,,0,
1999,2,Brazilian Grand Prix,McLaren,David Coulthard,Mika Häkkinen,28,75,,,,,,0,
1999,2,Brazilian Grand Prix,McLaren,Mika Häkkinen,David Coulthard,30,113,,,,,,1,
1999,2,Brazilian Grand Prix,Minardi,Marc Gené,Stéphane Sarrazin,25,1,,,,,,0,
1999,2,Brazilian Grand Prix,Minardi,Stéphane Sarrazin,Marc Gené,23,0,,,,,,1,
1999,2,Brazilian Grand Prix,Prost,Jarno Trulli,Olivier Panis,24,30,,,,,,0,
1999,2,Brazilian Grand Prix,Prost,Olivier Panis,Jarno Trulli,32,75,,,,,,1,
1999,2,Brazilian Grand Prix,Sauber,Jean Alesi,Pedro Diniz,34,152,,,,,,1,
1999,2,Brazilian Grand Prix,Sauber,Pedro Diniz,Jean Alesi,28,67,,,,,,0,
1999,2,Brazilian Grand Prix,Stewart,Johnny Herbert,Rubens Barrichello,34,129,,,,,,0,
1999,2,Brazilian Grand Prix,Stewart,Rubens Barrichello,Johnny Herbert,26,98,,,,,,1,
1999,2,Brazilian Grand Prix,Williams,Alessandro Zanardi,Ralf Schumacher,32,26,,,,,,0,
1999,2,Brazilian Grand Prix,Williams,Ralf Schumacher,Alessandro Zanardi,23,34,,,,,,1,
1999,3,San Marino Grand Prix,Arrows,Pedro de la Rosa,Toranosuke Takagi,28,2,,,,,,1,
1999,3,San Marino Grand Prix,Arrows,Toranosuke Takagi,Pedro de la Rosa,25,18,,,,,,0,
1999,3,San Marino Grand Prix,BAR,Jacques Villeneuve,Mika Salo,28,51,,,,,,1,
1999,3,San Marino Grand Prix,BAR,Mika Salo,Jacques Villeneuve,32,67,,,,,,0,
1999,3,San Marino Grand Prix,Benetton,Alexander Wurz,Giancarlo Fisichella,25,21,,,,,,0,
1999,3,San Marino Grand Prix,Benetton,Giancarlo Fisichella,Alexander Wurz,26,43,,,,,,1,
1999,3,San Marino Grand Prix,Ferrari,Eddie Irvine,Michael Schumacher,33,83,,,,,,0,
1999,3,San Marino Grand Prix,Ferrari,Michael Schumacher,Eddie Irvine,30,119,,,,,,1,
1999,3,San Marino Grand Prix,Jordan,Damon Hill,Heinz-Harald Frentzen,38,101,,,,,,0,
1999,3,San Marino Grand Prix,Jordan,Heinz-Harald Frentzen,Damon Hill,31,82,,,,,,1,
1999,3,San Marino Grand Prix,McLaren,David Coulthard,Mika Häkkinen,28,76,,,,,,0,
1999,3,San Marino Grand Prix,McLaren,Mika Häkkinen,David Coulthard,30,114,,,,,,1,
1999,3,San Marino Grand Prix,Minardi,Luca Badoer,Marc Gené,28,35,8,9,0.0,0.0,1,0,1
1999,3,San Marino Grand Prix,Minardi,Marc Gené,Luca Badoer,25,2,9,8,0.0,0.0,0,1,1
1999,3,San Marino Grand Prix,Prost,Jarno Trulli,Olivier Panis,24,31,,,,,,0,
1999,3,San Marino Grand Prix,Prost,Olivier Panis,Jarno Trulli,32,76,,,,,,1,
1999,3,San Marino Grand Prix,Sauber,Jean Alesi,Pedro Diniz,34,153,,,,,,1,
1999,3,San Marino Grand Prix,Sauber,Pedro Diniz,Jean Alesi,28,68,,,,,,0,
1999,3,San Marino Grand Prix,Stewart,Johnny Herbert,Rubens Barrichello,34,130,,,,,,0,
1999,3,San Marino Grand Prix,Stewart,Rubens Barrichello,Johnny Herbert,26,99,,,,,,1,
1999,3,San Marino Grand Prix,Williams,Alessandro Zanardi,Ralf Schumacher,32,27,,,,,,0,
1999,3,San Marino Grand Prix,Williams,Ralf Schumacher,Alessandro Zanardi,23,35,,,,,,1,
1999,4,Monaco Grand Prix,Benetton,Alexander Wurz,Giancarlo Fisichella,25,22,6,5,1.0,2.0,0,,1
1999,4,Monaco Grand Prix,Benetton,Giancarlo Fisichella,Alexander Wurz,26,44,5,6,2.0,1.0,1,,1
1999,4,Monaco Grand Prix,Ferrari,Eddie Irvine,Michael Schumacher,33,84,2,1,6.0,10.0,0,,1
1999,4,Monaco Grand Prix,Ferrari,Michael Schumacher,Eddie Irvine,30,120,1,2,10.0,6.0,1,,1
1999,5,Spanish Grand Prix,Arrows,Pedro de la Rosa,Toranosuke Takagi,28,4,11,12,0.0,0.0,1,,1
1999,5,Spanish Grand Prix,Arrows,Toranosuke Takagi,Pedro de la Rosa,25,20,12,11,0.0,0.0,0,,1
1999,5,Spanish Grand Prix,Benetton,Alexander Wurz,Giancarlo Fisichella,25,23,10,9,0.0,0.0,0,,1
1999,5,Spanish Grand Prix,Benetton,Giancarlo Fisichella,Alexander Wurz,26,45,9,10,0.0,0.0,1,,1
1999,5,Spanish Grand Prix,Ferrari,Eddie Irvine,Michael Schumacher,33,85,4,3,3.0,4.0,0,,1
1999,5,Spanish Grand Prix,Ferrari,Michael Schumacher,Eddie Irvine,30,121,3,4,4.0,3.0,1,,1
1999,5,Spanish Grand Prix,McLaren,David Coulthard,Mika Häkkinen,28,78,2,1,6.0,10.0,0,,1
1999,5,Spanish Grand Prix,McLaren,Mika Häkkinen,David Coulthard,30,116,1,2,10.0,6.0,1,,1
1999,6,Canadian Grand Prix,McLaren,David Coulthard,Mika Häkkinen,28,79,7,1,0.0,10.0,0,,0
1999,6,Canadian Grand Prix,McLaren,Mika Häkkinen,David Coulthard,30,117,1,7,10.0,0.0,1,,1
1999,6,Canadian Grand Prix,Minardi,Luca Badoer,Marc Gené,28,38,10,8,0.0,0.0,0,,0
1999,6,Canadian Grand Prix,Minardi,Marc Gené,Luca Badoer,25,5,8,10,0.0,0.0,1,,1
1999,7,French Grand Prix,Ferrari,Eddie Irvine,Michael Schumacher,33,87,6,5,1.0,2.0,0,,1
1999,7,French Grand Prix,Ferrari,Michael Schumacher,Eddie Irvine,30,123,5,6,2.0,1.0,1,,1
1999,7,French Grand Prix,Prost,Jarno Trulli,Olivier Panis,24,35,7,8,0.0,0.0,1,,1
1999,7,French Grand Prix,Prost,Olivier Panis,Jarno Trulli,32,80,8,7,0.0,0.0,0,,1
1999,8,British Grand Prix,Benetton,Alexander Wurz,Giancarlo Fisichella,25,26,10,7,0.0,0.0,0,,0
1999,8,British Grand Prix,Benetton,Giancarlo Fisichella,Alexander Wurz,26,48,7,10,0.0,0.0,1,,1
1999,8,British Grand Prix,Jordan,Damon Hill,Heinz-Harald Frentzen,38,106,5,4,2.0,3.0,0,,1
1999,8,British Grand Prix,Jordan,Heinz-Harald Frentzen,Damon Hill,32,87,4,5,3.0,2.0,1,,1
1999,8,British Grand Prix,Prost,Jarno Trulli,Olivier Panis,24,36,9,13,0.0,0.0,1,,1
1999,8,British Grand Prix,Prost,Olivier Panis,Jarno Trulli,32,81,13,9,0.0,0.0,0,,0
1999,8,British Grand Prix,Sauber,Jean Alesi,Pedro Diniz,35,158,14,6,0.0,1.0,0,,0
1999,8,British Grand Prix,Sauber,Pedro Diniz,Jean Alesi,29,73,6,14,1.0,0.0,1,,1
1999,8,British Grand Prix,Stewart,Johnny Herbert,Rubens Barrichello,35,135,12,8,0.0,0.0,0,,0
1999,8,British Grand Prix,Stewart,Rubens Barrichello,Johnny Herbert,27,104,8,12,0.0,0.0,1,,1
1999,8,British Grand Prix,Williams,Alessandro Zanardi,Ralf Schumacher,32,32,11,3,0.0,4.0,0,,0
1999,8,British Grand Prix,Williams,Ralf Schumacher,Alessandro Zanardi,24,40,3,11,4.0,0.0,1,,1
1999,9,Austrian Grand Prix,Ferrari,Eddie Irvine,Mika Salo,33,89,1,9,10.0,0.0,1,,1
1999,9,Austrian Grand Prix,Ferrari,Mika Salo,Eddie Irvine,32,70,9,1,0.0,10.0,0,,0
1999,9,Austrian Grand Prix,Jordan,Damon Hill,Heinz-Harald Frentzen,38,107,8,4,0.0,3.0,0,,0
1999,9,Austrian Grand Prix,Jordan,Heinz-Harald Frentzen,Damon Hill,32,88,4,8,3.0,0.0,1,,1
1999,9,Austrian Grand Prix,McLaren,David Coulthard,Mika Häkkinen,28,82,2,3,6.0,4.0,1,,1
1999,9,Austrian Grand Prix,McLaren,Mika Häkkinen,David Coulthard,30,120,3,2,4.0,6.0,0,,1
1999,9,Austrian Grand Prix,Minardi,Luca Badoer,Marc Gené,28,41,13,11,0.0,0.0,0,,0
1999,9,Austrian Grand Prix,Minardi,Marc Gené,Luca Badoer,25,8,11,13,0.0,0.0,1,,1
1999,9,Austrian Grand Prix,Prost,Jarno Trulli,Olivier Panis,25,37,7,10,0.0,0.0,1,,1
1999,9,Austrian Grand Prix,Prost,Olivier Panis,Jarno Trulli,32,82,10,7,0.0,0.0,0,,0
1999,10,German Grand Prix,Ferrari,Eddie Irvine,Mika Salo,33,90,1,2,10.0,6.0,1,,1
1999,10,German Grand Prix,Ferrari,Mika Salo,Eddie Irvine,32,71,2,1,6.0,10.0,0,,1
1999,10,German Grand Prix,Minardi,Luca Badoer,Marc Gené,28,42,10,9,0.0,0.0,0,,1
1999,10,German Grand Prix,Minardi,Marc Gené,Luca Badoer,25,9,9,10,0.0,0.0,1,,1
1999,11,Hungarian Grand Prix,Ferrari,Eddie Irvine,Mika Salo,33,91,3,12,4.0,0.0,1,,1
1999,11,Hungarian Grand Prix,Ferrari,Mika Salo,Eddie Irvine,32,72,12,3,0.0,4.0,0,,0
1999,11,Hungarian Grand Prix,Jordan,Damon Hill,Heinz-Harald Frentzen,38,109,6,4,1.0,3.0,0,,0
1999,11,Hungarian Grand Prix,Jordan,Heinz-Harald Frentzen,Damon Hill,32,90,4,6,3.0,1.0,1,,1
1999,11,Hungarian Grand Prix,McLaren,David Coulthard,Mika Häkkinen,28,84,2,1,6.0,10.0,0,,1
1999,11,Hungarian Grand Prix,McLaren,Mika Häkkinen,David Coulthard,30,122,1,2,10.0,6.0,1,,1
1999,11,Hungarian Grand Prix,Minardi,Luca Badoer,Marc Gené,28,43,14,17,0.0,0.0,1,,1
1999,11,Hungarian Grand Prix,Minardi,Marc Gené,Luca Badoer,25,10,17,14,0.0,0.0,0,,0
1999,11,Hungarian Grand Prix,Prost,Jarno Trulli,Olivier Panis,25,39,8,10,0.0,0.0,1,,1
1999,11,Hungarian Grand Prix,Prost,Olivier Panis,Jarno Trulli,32,84,10,8,0.0,0.0,0,,0
1999,11,Hungarian Grand Prix,Stewart,Johnny Herbert,Rubens Barrichello,35,138,11,5,0.0,2.0,0,,0
1999,11,Hungarian Grand Prix,Stewart,Rubens Barrichello,Johnny Herbert,27,107,5,11,2.0,0.0,1,,1
1999,12,Belgian Grand Prix,Benetton,Alexander Wurz,Giancarlo Fisichella,25,30,14,11,0.0,0.0,0,,0
1999,12,Belgian Grand Prix,Benetton,Giancarlo Fisichella,Alexander Wurz,26,52,11,14,0.0,0.0,1,,1
1999,12,Belgian Grand Prix,Ferrari,Eddie Irvine,Mika Salo,33,92,4,7,3.0,0.0,1,,1
1999,12,Belgian Grand Prix,Ferrari,Mika Salo,Eddie Irvine,32,73,7,4,0.0,3.0,0,,0
1999,12,Belgian Grand Prix,Jordan,Damon Hill,Heinz-Harald Frentzen,38,110,6,3,1.0,4.0,0,,0
1999,12,Belgian Grand Prix,Jordan,Heinz-Harald Frentzen,Damon Hill,32,91,3,6,4.0,1.0,1,,1
1999,12,Belgian Grand Prix,McLaren,David Coulthard,Mika Häkkinen,28,85,1,2,10.0,6.0,1,,1
1999,12,Belgian Grand Prix,McLaren,Mika Häkkinen,David Coulthard,30,123,2,1,6.0,10.0,0,,1
1999,12,Belgian Grand Prix,Prost,Jarno Trulli,Olivier Panis,25,40,12,13,0.0,0.0,1,,1
1999,12,Belgian Grand Prix,Prost,Olivier Panis,Jarno Trulli,32,85,13,12,0.0,0.0,0,,1
1999,12,Belgian Grand Prix,Williams,Alessandro Zanardi,Ralf Schumacher,32,36,8,5,0.0,2.0,0,,0
1999,12,Belgian Grand Prix,Williams,Ralf Schumacher,Alessandro Zanardi,24,44,5,8,2.0,0.0,1,,1
1999,13,Italian Grand Prix,Ferrari,Eddie Irvine,Mika Salo,33,93,6,3,1.0,4.0,0,,0
1999,13,Italian Grand Prix,Ferrari,Mika Salo,Eddie Irvine,32,74,3,6,4.0,1.0,1,,1
1999,13,Italian Grand Prix,Jordan,Damon Hill,Heinz-Harald Frentzen,38,111,10,1,0.0,10.0,0,,0
1999,13,Italian Grand Prix,Jordan,Heinz-Harald Frentzen,Damon Hill,32,92,1,10,10.0,0.0,1,,1
1999,13,Italian Grand Prix,Williams,Alessandro Zanardi,Ralf Schumacher,32,37,7,2,0.0,6.0,0,,0
1999,13,Italian Grand Prix,Williams,Ralf Schumacher,Alessandro Zanardi,24,45,2,7,6.0,0.0,1,,1
1999,14,European Grand Prix,Prost,Jarno Trulli,Olivier Panis,25,42,2,9,6.0,0.0,1,,1
1999,14,European Grand Prix,Prost,Olivier Panis,Jarno Trulli,33,87,9,2,0.0,6.0,0,,0
1999,14,European Grand Prix,Stewart,Johnny Herbert,Rubens Barrichello,35,141,1,3,10.0,4.0,1,,1
1999,14,European Grand Prix,Stewart,Rubens Barrichello,Johnny Herbert,27,110,3,1,4.0,10.0,0,,0
1999,15,Malaysian Grand Prix,Benetton,Alexander Wurz,Giancarlo Fisichella,25,33,8,11,0.0,0.0,1,,1
1999,15,Malaysian Grand Prix,Benetton,Giancarlo Fisichella,Alexander Wurz,26,55,11,8,0.0,0.0,0,,0
1999,15,Malaysian Grand Prix,Ferrari,Eddie Irvine,Michael Schumacher,33,95,1,2,10.0,6.0,1,,1
1999,15,Malaysian Grand Prix,Ferrari,Michael Schumacher,Eddie Irvine,30,125,2,1,6.0,10.0,0,,1
1999,15,Malaysian Grand Prix,Stewart,Johnny Herbert,Rubens Barrichello,35,142,4,5,3.0,2.0,1,,1
1999,15,Malaysian Grand Prix,Stewart,Rubens Barrichello,Johnny Herbert,27,111,5,4,2.0,3.0,0,,1
1999,16,Japanese Grand Prix,BAR,Jacques Villeneuve,Ricardo Zonta,28,64,9,12,0.0,0.0,1,,1
1999,16,Japanese Grand Prix,BAR,Ricardo Zonta,Jacques Villeneuve,23,11,12,9,0.0,0.0,0,,0
1999,16,Japanese Grand Prix,Ferrari,Eddie Irvine,Michael Schumacher,33,96,3,2,4.0,6.0,0,,1
1999,16,Japanese Grand Prix,Ferrari,Michael Schumacher,Eddie Irvine,30,126,2,3,6.0,4.0,1,,1
1999,16,Japanese Grand Prix,Sauber,Jean Alesi,Pedro Diniz,35,166,6,11,1.0,0.0,1,,1
1999,16,Japanese Grand Prix,Sauber,Pedro Diniz,Jean Alesi,29,81,11,6,0.0,1.0,0,,0
1999,16,Japanese Grand Prix,Stewart,Johnny Herbert,Rubens Barrichello,35,143,7,8,0.0,0.0,1,,1
1999,16,Japanese Grand Prix,Stewart,Rubens Barrichello,Johnny Herbert,27,112,8,7,0.0,0.0,0,,1
2000,1,Australian Grand Prix,Arrows,Jos Verstappen,Pedro de la Rosa,28,56,,,,,,0,
2000,1,Australian Grand Prix,Arrows,Pedro de la Rosa,Jos Verstappen,29,15,,,,,,1,
2000,1,Australian Grand Prix,BAR,Jacques Villeneuve,Ricardo Zonta,28,65,4,6,3.0,1.0,1,1,1
2000,1,Australian Grand Prix,BAR,Ricardo Zonta,Jacques Villeneuve,23,12,6,4,1.0,3.0,0,0,0
2000,1,Australian Grand Prix,Benetton,Alexander Wurz,Giancarlo Fisichella,26,35,7,5,0.0,2.0,0,0,0
2000,1,Australian Grand Prix,Benetton,Giancarlo Fisichella,Alexander Wurz,27,57,5,7,2.0,0.0,1,1,1
2000,1,Australian Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,31,127,1,2,10.0,6.0,1,1,1
2000,1,Australian Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,27,113,2,1,6.0,10.0,0,0,1
2000,1,Australian Grand Prix,Jaguar,Eddie Irvine,Johnny Herbert,34,97,,,,,,1,
2000,1,Australian Grand Prix,Jaguar,Johnny Herbert,Eddie Irvine,35,144,,,,,,0,
2000,1,Australian Grand Prix,Jordan,Heinz-Harald Frentzen,Jarno Trulli,32,96,,,,,,1,
2000,1,Australian Grand Prix,Jordan,Jarno Trulli,Heinz-Harald Frentzen,25,44,,,,,,0,
2000,1,Australian Grand Prix,McLaren,David Coulthard,Mika Häkkinen,28,90,,,,,,0,
2000,1,Australian Grand Prix,McLaren,Mika Häkkinen,David Coulthard,31,128,,,,,,1,
2000,1,Australian Grand Prix,Minardi,Gastón Mazzacane,Marc Gené,24,0,,,,,,0,
2000,1,Australian Grand Prix,Minardi,Marc Gené,Gastón Mazzacane,25,16,,,,,,1,
2000,1,Australian Grand Prix,Prost,Jean Alesi,Nick Heidfeld,35,167,,,,,,0,
2000,1,Australian Grand Prix,Prost,Nick Heidfeld,Jean Alesi,22,0,,,,,,1,
2000,1,Australian Grand Prix,Sauber,Mika Salo,Pedro Diniz,33,76,,,,,,1,
2000,1,Australian Grand Prix,Sauber,Pedro Diniz,Mika Salo,29,82,,,,,,0,
2000,1,Australian Grand Prix,Williams,Jenson Button,Ralf Schumacher,20,0,,,,,,0,
2000,1,Australian Grand Prix,Williams,Ralf Schumacher,Jenson Button,24,49,,,,,,1,
2000,2,Brazilian Grand Prix,Arrows,Jos Verstappen,Pedro de la Rosa,28,57,7,8,0.0,0.0,1,,1
2000,2,Brazilian Grand Prix,Arrows,Pedro de la Rosa,Jos Verstappen,29,16,8,7,0.0,0.0,0,,1
2000,2,Brazilian Grand Prix,Jordan,Heinz-Harald Frentzen,Jarno Trulli,32,97,3,4,4.0,3.0,1,,1
2000,2,Brazilian Grand Prix,Jordan,Jarno Trulli,Heinz-Harald Frentzen,25,45,4,3,3.0,4.0,0,,1
2000,2,Brazilian Grand Prix,Williams,Jenson Button,Ralf Schumacher,20,1,6,5,1.0,2.0,0,,1
2000,2,Brazilian Grand Prix,Williams,Ralf Schumacher,Jenson Button,24,50,5,6,2.0,1.0,1,,1
2000,3,San Marino Grand Prix,Arrows,Jos Verstappen,Pedro de la Rosa,28,58,,,,,,0,
2000,3,San Marino Grand Prix,Arrows,Pedro de la Rosa,Jos Verstappen,29,17,,,,,,1,
2000,3,San Marino Grand Prix,BAR,Jacques Villeneuve,Ricardo Zonta,29,67,5,12,2.0,0.0,1,1,1
2000,3,San Marino Grand Prix,BAR,Ricardo Zonta,Jacques Villeneuve,24,14,12,5,0.0,2.0,0,0,0
2000,3,San Marino Grand Prix,Benetton,Alexander Wurz,Giancarlo Fisichella,26,37,9,11,0.0,0.0,1,1,1
2000,3,San Marino Grand Prix,Benetton,Giancarlo Fisichella,Alexander Wurz,27,59,11,9,0.0,0.0,0,0,0
2000,3,San Marino Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,31,129,1,4,10.0,3.0,1,1,1
2000,3,San Marino Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,27,115,4,1,3.0,10.0,0,0,0
2000,3,San Marino Grand Prix,Jaguar,Eddie Irvine,Johnny Herbert,34,99,7,10,0.0,0.0,1,1,1
2000,3,San Marino Grand Prix,Jaguar,Johnny Herbert,Eddie Irvine,35,146,10,7,0.0,0.0,0,0,0
2000,3,San Marino Grand Prix,Jordan,Heinz-Harald Frentzen,Jarno Trulli,32,98,,,,,,1,
2000,3,San Marino Grand Prix,Jordan,Jarno Trulli,Heinz-Harald Frentzen,25,46,,,,,,0,
2000,3,San Marino Grand Prix,McLaren,David Coulthard,Mika Häkkinen,29,92,3,2,4.0,6.0,0,0,1
2000,3,San Marino Grand Prix,McLaren,Mika Häkkinen,David Coulthard,31,130,2,3,6.0,4.0,1,1,1
2000,3,San Marino Grand Prix,Minardi,Gastón Mazzacane,Marc Gené,24,2,,,,,,1,
2000,3,San Marino Grand Prix,Minardi,Marc Gené,Gastón Mazzacane,26,18,,,,,,0,
2000,3,San Marino Grand Prix,Prost,Jean Alesi,Nick Heidfeld,35,169,,,,,,1,
2000,3,San Marino Grand Prix,Prost,Nick Heidfeld,Jean Alesi,22,2,,,,,,0,
2000,3,San Marino Grand Prix,Sauber,Mika Salo,Pedro Diniz,33,77,6,8,1.0,0.0,1,0,1
2000,3,San Marino Grand Prix,Sauber,Pedro Diniz,Mika Salo,29,83,8,6,0.0,1.0,0,1,0
2000,3,San Marino Grand Prix,Williams,Jenson Button,Ralf Schumacher,20,2,,,,,,0,
2000,3,San Marino Grand Prix,Williams,Ralf Schumacher,Jenson Button,24,51,,,,,,1,
2000,4,British Grand Prix,Arrows,Jos Verstappen,Pedro de la Rosa,28,59,,,,,,1,
2000,4,British Grand Prix,Arrows,Pedro de la Rosa,Jos Verstappen,29,18,,,,,,0,
2000,4,British Grand Prix,BAR,Jacques Villeneuve,Ricardo Zonta,29,68,,,,,,1,
2000,4,British Grand Prix,BAR,Ricardo Zonta,Jacques Villeneuve,24,15,,,,,,0,
2000,4,British Grand Prix,Benetton,Alexander Wurz,Giancarlo Fisichella,26,38,9,7,0.0,0.0,0,0,0
2000,4,British Grand Prix,Benetton,Giancarlo Fisichella,Alexander Wurz,27,60,7,9,0.0,0.0,1,1,1
2000,4,British Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,31,130,,,,,,0,
2000,4,British Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,27,116,,,,,,1,
2000,4,British Grand Prix,Jaguar,Eddie Irvine,Johnny Herbert,34,100,13,12,0.0,0.0,0,1,1
2000,4,British Grand Prix,Jaguar,Johnny Herbert,Eddie Irvine,35,147,12,13,0.0,0.0,1,0,1
2000,4,British Grand Prix,Jordan,Heinz-Harald Frentzen,Jarno Trulli,32,99,17,6,0.0,1.0,0,1,0
2000,4,British Grand Prix,Jordan,Jarno Trulli,Heinz-Harald Frentzen,25,47,6,17,1.0,0.0,1,0,1
2000,4,British Grand Prix,McLaren,David Coulthard,Mika Häkkinen,29,93,1,2,10.0,6.0,1,0,1
2000,4,British Grand Prix,McLaren,Mika Häkkinen,David Coulthard,31,131,2,1,6.0,10.0,0,1,1
2000,4,British Grand Prix,Minardi,Gastón Mazzacane,Marc Gené,24,3,15,14,0.0,0.0,0,0,1
2000,4,British Grand Prix,Minardi,Marc Gené,Gastón Mazzacane,26,19,14,15,0.0,0.0,1,1,1
2000,4,British Grand Prix,Prost,Jean Alesi,Nick Heidfeld,35,170,,,,,,1,
2000,4,British Grand Prix,Prost,Nick Heidfeld,Jean Alesi,22,3,,,,,,0,
2000,4,British Grand Prix,Sauber,Mika Salo,Pedro Diniz,33,78,8,11,0.0,0.0,1,0,1
2000,4,British Grand Prix,Sauber,Pedro Diniz,Mika Salo,29,84,11,8,0.0,0.0,0,1,0
2000,4,British Grand Prix,Williams,Jenson Button,Ralf Schumacher,20,3,5,4,2.0,3.0,0,1,1
2000,4,British Grand Prix,Williams,Ralf Schumacher,Jenson Button,24,52,4,5,3.0,2.0,1,0,1
2000,5,Spanish Grand Prix,Benetton,Alexander Wurz,Giancarlo Fisichella,26,39,10,9,0.0,0.0,0,,1
2000,5,Spanish Grand Prix,Benetton,Giancarlo Fisichella,Alexander Wurz,27,61,9,10,0.0,0.0,1,,1
2000,5,Spanish Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,31,131,5,3,2.0,4.0,0,,0
2000,5,Spanish Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,27,117,3,5,4.0,2.0,1,,1
2000,5,Spanish Grand Prix,Jaguar,Eddie Irvine,Johnny Herbert,34,101,11,13,0.0,0.0,1,,1
2000,5,Spanish Grand Prix,Jaguar,Johnny Herbert,Eddie Irvine,35,148,13,11,0.0,0.0,0,,0
2000,5,Spanish Grand Prix,Jordan,Heinz-Harald Frentzen,Jarno Trulli,32,100,6,12,1.0,0.0,1,,1
2000,5,Spanish Grand Prix,Jordan,Jarno Trulli,Heinz-Harald Frentzen,25,48,12,6,0.0,1.0,0,,0
2000,5,Spanish Grand Prix,McLaren,David Coulthard,Mika Häkkinen,29,94,2,1,6.0,10.0,0,,1
2000,5,Spanish Grand Prix,McLaren,Mika Häkkinen,David Coulthard,31,132,1,2,10.0,6.0,1,,1
2000,5,Spanish Grand Prix,Minardi,Gastón Mazzacane,Marc Gené,24,4,15,14,0.0,0.0,0,,1
2000,5,Spanish Grand Prix,Minardi,Marc Gené,Gastón Mazzacane,26,20,14,15,0.0,0.0,1,,1
2000,6,European Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,31,132,1,4,10.0,3.0,1,,1
2000,6,European Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,27,118,4,1,3.0,10.0,0,,0
2000,6,European Grand Prix,McLaren,David Coulthard,Mika Häkkinen,29,95,3,2,4.0,6.0,0,,1
2000,6,European Grand Prix,McLaren,Mika Häkkinen,David Coulthard,31,133,2,3,6.0,4.0,1,,1
2000,7,Monaco Grand Prix,Jaguar,Eddie Irvine,Johnny Herbert,34,103,4,9,3.0,0.0,1,,1
2000,7,Monaco Grand Prix,Jaguar,Johnny Herbert,Eddie Irvine,35,150,9,4,0.0,3.0,0,,0
2000,7,Monaco Grand Prix,McLaren,David Coulthard,Mika Häkkinen,29,96,1,6,10.0,1.0,1,,1
2000,7,Monaco Grand Prix,McLaren,Mika Häkkinen,David Coulthard,31,134,6,1,1.0,10.0,0,,0
2000,8,Canadian Grand Prix,Benetton,Alexander Wurz,Giancarlo Fisichella,26,42,9,3,0.0,4.0,0,,0
2000,8,Canadian Grand Prix,Benetton,Giancarlo Fisichella,Alexander Wurz,27,64,3,9,4.0,0.0,1,,1
2000,8,Canadian Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,31,134,1,2,10.0,6.0,1,,1
2000,8,Canadian Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,28,120,2,1,6.0,10.0,0,,1
2000,8,Canadian Grand Prix,McLaren,David Coulthard,Mika Häkkinen,29,97,7,4,0.0,3.0,0,,0
2000,8,Canadian Grand Prix,McLaren,Mika Häkkinen,David Coulthard,31,135,4,7,3.0,0.0,1,,1
2000,9,French Grand Prix,Jordan,Heinz-Harald Frentzen,Jarno Trulli,33,104,7,6,0.0,1.0,0,,1
2000,9,French Grand Prix,Jordan,Jarno Trulli,Heinz-Harald Frentzen,25,52,6,7,1.0,0.0,1,,1
2000,9,French Grand Prix,McLaren,David Coulthard,Mika Häkkinen,29,98,1,2,10.0,6.0,1,,1
2000,9,French Grand Prix,McLaren,Mika Häkkinen,David Coulthard,31,136,2,1,6.0,10.0,0,,1
2000,9,French Grand Prix,Prost,Jean Alesi,Nick Heidfeld,36,175,14,12,0.0,0.0,0,,0
2000,9,French Grand Prix,Prost,Nick Heidfeld,Jean Alesi,23,7,12,14,0.0,0.0,1,,1
2000,9,French Grand Prix,Sauber,Mika Salo,Pedro Diniz,33,83,10,11,0.0,0.0,1,,1
2000,9,French Grand Prix,Sauber,Pedro Diniz,Mika Salo,30,89,11,10,0.0,0.0,0,,1
2000,9,French Grand Prix,Williams,Jenson Button,Ralf Schumacher,20,8,8,5,0.0,2.0,0,,0
2000,9,French Grand Prix,Williams,Ralf Schumacher,Jenson Button,25,57,5,8,2.0,0.0,1,,1
2000,10,Austrian Grand Prix,Jaguar,Johnny Herbert,Luciano Burti,36,153,7,11,0.0,0.0,1,,1
2000,10,Austrian Grand Prix,Jaguar,Luciano Burti,Johnny Herbert,25,0,11,7,0.0,0.0,0,,0
2000,10,Austrian Grand Prix,McLaren,David Coulthard,Mika Häkkinen,29,99,2,1,6.0,10.0,0,,1
2000,10,Austrian Grand Prix,McLaren,Mika Häkkinen,David Coulthard,31,137,1,2,10.0,6.0,1,,1
2000,10,Austrian Grand Prix,Minardi,Gastón Mazzacane,Marc Gené,25,9,12,8,0.0,0.0,0,,0
2000,10,Austrian Grand Prix,Minardi,Marc Gené,Gastón Mazzacane,26,25,8,12,0.0,0.0,1,,1
2000,10,Austrian Grand Prix,Sauber,Mika Salo,Pedro Diniz,33,84,6,9,1.0,0.0,1,,1
2000,10,Austrian Grand Prix,Sauber,Pedro Diniz,Mika Salo,30,90,9,6,0.0,1.0,0,,0
2000,11,German Grand Prix,McLaren,David Coulthard,Mika Häkkinen,29,100,3,2,4.0,6.0,0,,1
2000,11,German Grand Prix,McLaren,Mika Häkkinen,David Coulthard,31,138,2,3,6.0,4.0,1,,1
2000,11,German Grand Prix,Williams,Jenson Button,Ralf Schumacher,20,10,4,7,3.0,0.0,1,,1
2000,11,German Grand Prix,Williams,Ralf Schumacher,Jenson Button,25,59,7,4,0.0,3.0,0,,0
2000,12,Hungarian Grand Prix,Arrows,Jos Verstappen,Pedro de la Rosa,28,67,13,16,0.0,0.0,1,,1
2000,12,Hungarian Grand Prix,Arrows,Pedro de la Rosa,Jos Verstappen,29,25,16,13,0.0,0.0,0,,0
2000,12,Hungarian Grand Prix,BAR,Jacques Villeneuve,Ricardo Zonta,29,76,12,14,0.0,0.0,1,,1
2000,12,Hungarian Grand Prix,BAR,Ricardo Zonta,Jacques Villeneuve,24,23,14,12,0.0,0.0,0,,0
2000,12,Hungarian Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,31,138,2,4,6.0,3.0,1,,1
2000,12,Hungarian Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,28,124,4,2,3.0,6.0,0,,0
2000,12,Hungarian Grand Prix,Jordan,Heinz-Harald Frentzen,Jarno Trulli,33,107,6,7,1.0,0.0,1,,1
2000,12,Hungarian Grand Prix,Jordan,Jarno Trulli,Heinz-Harald Frentzen,26,55,7,6,0.0,1.0,0,,1
2000,12,Hungarian Grand Prix,McLaren,David Coulthard,Mika Häkkinen,29,101,3,1,4.0,10.0,0,,0
2000,12,Hungarian Grand Prix,McLaren,Mika Häkkinen,David Coulthard,31,139,1,3,10.0,4.0,1,,1
2000,12,Hungarian Grand Prix,Williams,Jenson Button,Ralf Schumacher,20,11,9,5,0.0,2.0,0,,0
2000,12,Hungarian Grand Prix,Williams,Ralf Schumacher,Jenson Button,25,60,5,9,2.0,0.0,1,,1
2000,13,Belgian Grand Prix,Arrows,Jos Verstappen,Pedro de la Rosa,28,68,15,16,0.0,0.0,1,,1
2000,13,Belgian Grand Prix,Arrows,Pedro de la Rosa,Jos Verstappen,29,26,16,15,0.0,0.0,0,,1
2000,13,Belgian Grand Prix,BAR,Jacques Villeneuve,Ricardo Zonta,29,77,7,12,0.0,0.0,1,,1
2000,13,Belgian Grand Prix,BAR,Ricardo Zonta,Jacques Villeneuve,24,24,12,7,0.0,0.0,0,,0
2000,13,Belgian Grand Prix,Jaguar,Eddie Irvine,Johnny Herbert,34,108,10,8,0.0,0.0,0,,0
2000,13,Belgian Grand Prix,Jaguar,Johnny Herbert,Eddie Irvine,36,156,8,10,0.0,0.0,1,,1
2000,13,Belgian Grand Prix,McLaren,David Coulthard,Mika Häkkinen,29,102,4,1,3.0,10.0,0,,0
2000,13,Belgian Grand Prix,McLaren,Mika Häkkinen,David Coulthard,31,140,1,4,10.0,3.0,1,,1
2000,13,Belgian Grand Prix,Minardi,Gastón Mazzacane,Marc Gené,25,12,17,14,0.0,0.0,0,,0
2000,13,Belgian Grand Prix,Minardi,Marc Gené,Gastón Mazzacane,26,28,14,17,0.0,0.0,1,,1
2000,13,Belgian Grand Prix,Sauber,Mika Salo,Pedro Diniz,33,87,9,11,0.0,0.0,1,,1
2000,13,Belgian Grand Prix,Sauber,Pedro Diniz,Mika Salo,30,93,11,9,0.0,0.0,0,,0
2000,13,Belgian Grand Prix,Williams,Jenson Button,Ralf Schumacher,20,12,5,3,2.0,4.0,0,,0
2000,13,Belgian Grand Prix,Williams,Ralf Schumacher,Jenson Button,25,61,3,5,4.0,2.0,1,,1
2000,14,Italian Grand Prix,Benetton,Alexander Wurz,Giancarlo Fisichella,26,48,5,11,2.0,0.0,1,,1
2000,14,Italian Grand Prix,Benetton,Giancarlo Fisichella,Alexander Wurz,27,70,11,5,0.0,2.0,0,,0
2000,14,Italian Grand Prix,Minardi,Gastón Mazzacane,Marc Gené,25,13,10,9,0.0,0.0,0,,1
2000,14,Italian Grand Prix,Minardi,Marc Gené,Gastón Mazzacane,26,29,9,10,0.0,0.0,1,,1
2000,14,Italian Grand Prix,Sauber,Mika Salo,Pedro Diniz,33,88,7,8,0.0,0.0,1,,1
2000,14,Italian Grand Prix,Sauber,Pedro Diniz,Mika Salo,30,94,8,7,0.0,0.0,0,,1
2000,15,United States Grand Prix,BAR,Jacques Villeneuve,Ricardo Zonta,29,79,4,6,3.0,1.0,1,,1
2000,15,United States Grand Prix,BAR,Ricardo Zonta,Jacques Villeneuve,24,26,6,4,1.0,3.0,0,,0
2000,15,United States Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,31,141,1,2,10.0,6.0,1,,1
2000,15,United States Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,28,127,2,1,6.0,10.0,0,,1
2000,15,United States Grand Prix,Jaguar,Eddie Irvine,Johnny Herbert,34,110,7,11,0.0,0.0,1,,1
2000,15,United States Grand Prix,Jaguar,Johnny Herbert,Eddie Irvine,36,158,11,7,0.0,0.0,0,,0
2000,16,Japanese Grand Prix,Arrows,Jos Verstappen,Pedro de la Rosa,28,71,,,,,,0,
2000,16,Japanese Grand Prix,Arrows,Pedro de la Rosa,Jos Verstappen,29,29,,,,,,1,
2000,16,Japanese Grand Prix,BAR,Jacques Villeneuve,Ricardo Zonta,29,80,6,9,1.0,0.0,1,1,1
2000,16,Japanese Grand Prix,BAR,Ricardo Zonta,Jacques Villeneuve,24,27,9,6,0.0,1.0,0,0,0
2000,16,Japanese Grand Prix,Benetton,Alexander Wurz,Giancarlo Fisichella,26,50,,,,,,1,
2000,16,Japanese Grand Prix,Benetton,Giancarlo Fisichella,Alexander Wurz,27,72,,,,,,0,
2000,16,Japanese Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,31,142,1,4,10.0,3.0,1,1,1
2000,16,Japanese Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,28,128,4,1,3.0,10.0,0,0,0
2000,16,Japanese Grand Prix,Jaguar,Eddie Irvine,Johnny Herbert,34,111,8,7,0.0,0.0,0,1,1
2000,16,Japanese Grand Prix,Jaguar,Johnny Herbert,Eddie Irvine,36,159,7,8,0.0,0.0,1,0,1
2000,16,Japanese Grand Prix,Jordan,Heinz-Harald Frentzen,Jarno Trulli,33,111,,,,,,1,
2000,16,Japanese Grand Prix,Jordan,Jarno Trulli,Heinz-Harald Frentzen,26,59,,,,,,0,
2000,16,Japanese Grand Prix,McLaren,David Coulthard,Mika Häkkinen,29,105,3,2,4.0,6.0,0,0,1
2000,16,Japanese Grand Prix,McLaren,Mika Häkkinen,David Coulthard,32,143,2,3,6.0,4.0,1,1,1
2000,16,Japanese Grand Prix,Minardi,Gastón Mazzacane,Marc Gené,25,15,,,,,,0,
2000,16,Japanese Grand Prix,Minardi,Marc Gené,Gastón Mazzacane,26,31,,,,,,1,
2000,16,Japanese Grand Prix,Prost,Jean Alesi,Nick Heidfeld,36,182,,,,,,0,
2000,16,Japanese Grand Prix,Prost,Nick Heidfeld,Jean Alesi,23,14,,,,,,1,
2000,16,Japanese Grand Prix,Sauber,Mika Salo,Pedro Diniz,33,90,10,11,0.0,0.0,1,1,1
2000,16,Japanese Grand Prix,Sauber,Pedro Diniz,Mika Salo,30,96,11,10,0.0,0.0,0,0,1
2000,16,Japanese Grand Prix,Williams,Jenson Button,Ralf Schumacher,20,15,,,,,,1,
2000,16,Japanese Grand Prix,Williams,Ralf Schumacher,Jenson Button,25,64,,,,,,0,
2000,17,Malaysian Grand Prix,Benetton,Alexander Wurz,Giancarlo Fisichella,26,51,7,9,0.0,0.0,1,,1
2000,17,Malaysian Grand Prix,Benetton,Giancarlo Fisichella,Alexander Wurz,27,73,9,7,0.0,0.0,0,,0
2000,17,Malaysian Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,31,143,1,3,10.0,4.0,1,,1
2000,17,Malaysian Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,28,129,3,1,4.0,10.0,0,,0
2000,17,Malaysian Grand Prix,McLaren,David Coulthard,Mika Häkkinen,29,106,2,4,6.0,3.0,1,,1
2000,17,Malaysian Grand Prix,McLaren,Mika Häkkinen,David Coulthard,32,144,4,2,3.0,6.0,0,,0
2001,1,Australian Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,32,144,1,3,10.0,4.0,1,,1
2001,1,Australian Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,28,130,3,1,4.0,10.0,0,,0
2001,1,Australian Grand Prix,Jaguar,Eddie Irvine,Luciano Burti,35,113,11,8,0.0,0.0,0,,0
2001,1,Australian Grand Prix,Jaguar,Luciano Burti,Eddie Irvine,25,1,8,11,0.0,0.0,1,,1
2001,1,Australian Grand Prix,Sauber,Kimi Räikkönen,Nick Heidfeld,21,0,6,4,1.0,3.0,0,,0
2001,1,Australian Grand Prix,Sauber,Nick Heidfeld,Kimi Räikkönen,23,16,4,6,3.0,1.0,1,,1
2001,2,Malaysian Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,32,145,1,2,10.0,6.0,1,,1
2001,2,Malaysian Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,28,131,2,1,6.0,10.0,0,,1
2001,2,Malaysian Grand Prix,Jordan,Heinz-Harald Frentzen,Jarno Trulli,33,114,4,8,3.0,0.0,1,,1
2001,2,Malaysian Grand Prix,Jordan,Jarno Trulli,Heinz-Harald Frentzen,26,62,8,4,0.0,3.0,0,,0
2001,2,Malaysian Grand Prix,McLaren,David Coulthard,Mika Häkkinen,29,108,3,6,4.0,1.0,1,,1
2001,2,Malaysian Grand Prix,McLaren,Mika Häkkinen,David Coulthard,32,146,6,3,1.0,4.0,0,,0
2001,2,Malaysian Grand Prix,Minardi,Fernando Alonso,Tarso Marques,19,1,13,14,0.0,0.0,1,,1
2001,2,Malaysian Grand Prix,Minardi,Tarso Marques,Fernando Alonso,25,13,14,13,0.0,0.0,0,,1
2001,2,Malaysian Grand Prix,Prost,Gastón Mazzacane,Jean Alesi,25,18,12,9,0.0,0.0,0,,0
2001,2,Malaysian Grand Prix,Prost,Jean Alesi,Gastón Mazzacane,36,185,9,12,0.0,0.0,1,,1
2001,3,Brazilian Grand Prix,BAR,Jacques Villeneuve,Olivier Panis,29,84,7,4,0.0,3.0,0,,0
2001,3,Brazilian Grand Prix,BAR,Olivier Panis,Jacques Villeneuve,34,92,4,7,3.0,0.0,1,,1
2001,3,Brazilian Grand Prix,Benetton,Giancarlo Fisichella,Jenson Button,28,76,6,10,1.0,0.0,1,,1
2001,3,Brazilian Grand Prix,Benetton,Jenson Button,Giancarlo Fisichella,21,19,10,6,0.0,1.0,0,,0
2001,4,San Marino Grand Prix,Jordan,Heinz-Harald Frentzen,Jarno Trulli,33,116,6,5,1.0,2.0,0,,1
2001,4,San Marino Grand Prix,Jordan,Jarno Trulli,Heinz-Harald Frentzen,26,64,5,6,2.0,1.0,1,,1
2001,4,San Marino Grand Prix,McLaren,David Coulthard,Mika Häkkinen,30,110,2,4,6.0,3.0,1,,1
2001,4,San Marino Grand Prix,McLaren,Mika Häkkinen,David Coulthard,32,148,4,2,3.0,6.0,0,,0
2001,5,Spanish Grand Prix,BAR,Jacques Villeneuve,Olivier Panis,30,86,3,7,4.0,0.0,1,,1
2001,5,Spanish Grand Prix,BAR,Olivier Panis,Jacques Villeneuve,34,94,7,3,0.0,4.0,0,,0
2001,5,Spanish Grand Prix,Benetton,Giancarlo Fisichella,Jenson Button,28,78,14,15,0.0,0.0,1,,1
2001,5,Spanish Grand Prix,Benetton,Jenson Button,Giancarlo Fisichella,21,21,15,14,0.0,0.0,0,,1
2001,5,Spanish Grand Prix,Minardi,Fernando Alonso,Tarso Marques,19,4,13,16,0.0,0.0,1,,1
2001,5,Spanish Grand Prix,Minardi,Tarso Marques,Fernando Alonso,25,16,16,13,0.0,0.0,0,,0
2001,5,Spanish Grand Prix,Prost,Jean Alesi,Luciano Burti,36,188,10,11,0.0,0.0,1,,1
2001,5,Spanish Grand Prix,Prost,Luciano Burti,Jean Alesi,26,5,11,10,0.0,0.0,0,,1
2001,5,Spanish Grand Prix,Sauber,Kimi Räikkönen,Nick Heidfeld,21,4,8,6,0.0,1.0,0,,0
2001,5,Spanish Grand Prix,Sauber,Nick Heidfeld,Kimi Räikkönen,23,20,6,8,1.0,0.0,1,,1
2001,6,Austrian Grand Prix,BAR,Jacques Villeneuve,Olivier Panis,30,87,8,5,0.0,2.0,0,,0
2001,6,Austrian Grand Prix,BAR,Olivier Panis,Jacques Villeneuve,34,95,5,8,2.0,0.0,1,,1
2001,6,Austrian Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,32,149,2,3,6.0,4.0,1,,1
2001,6,Austrian Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,28,135,3,2,4.0,6.0,0,,1
2001,6,Austrian Grand Prix,Prost,Jean Alesi,Luciano Burti,36,189,10,11,0.0,0.0,1,,1
2001,6,Austrian Grand Prix,Prost,Luciano Burti,Jean Alesi,26,6,11,10,0.0,0.0,0,,1
2001,6,Austrian Grand Prix,Sauber,Kimi Räikkönen,Nick Heidfeld,21,5,4,9,3.0,0.0,1,,1
2001,6,Austrian Grand Prix,Sauber,Nick Heidfeld,Kimi Räikkönen,24,21,9,4,0.0,3.0,0,,0
2001,7,Monaco Grand Prix,Arrows,Enrique Bernoldi,Jos Verstappen,22,6,9,8,0.0,0.0,0,,1
2001,7,Monaco Grand Prix,Arrows,Jos Verstappen,Enrique Bernoldi,29,79,8,9,0.0,0.0,1,,1
2001,7,Monaco Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,32,150,1,2,10.0,6.0,1,,1
2001,7,Monaco Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,29,136,2,1,6.0,10.0,0,,1
2001,8,Canadian Grand Prix,Prost,Jean Alesi,Luciano Burti,36,191,5,8,2.0,0.0,1,,1
2001,8,Canadian Grand Prix,Prost,Luciano Burti,Jean Alesi,26,8,8,5,0.0,2.0,0,,0
2001,9,European Grand Prix,Benetton,Giancarlo Fisichella,Jenson Button,28,82,11,13,0.0,0.0,1,,1
2001,9,European Grand Prix,Benetton,Jenson Button,Giancarlo Fisichella,21,25,13,11,0.0,0.0,0,,0
2001,9,European Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,32,152,1,5,10.0,2.0,1,,1
2001,9,European Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,29,138,5,1,2.0,10.0,0,,0
2001,9,European Grand Prix,Jaguar,Eddie Irvine,Pedro de la Rosa,35,121,7,8,0.0,0.0,1,,1
2001,9,European Grand Prix,Jaguar,Pedro de la Rosa,Eddie Irvine,30,35,8,7,0.0,0.0,0,,1
2001,9,European Grand Prix,McLaren,David Coulthard,Mika Häkkinen,30,115,3,6,4.0,1.0,1,,1
2001,9,European Grand Prix,McLaren,Mika Häkkinen,David Coulthard,32,153,6,3,1.0,4.0,0,,0
2001,9,European Grand Prix,Williams,Juan Pablo Montoya,Ralf Schumacher,25,8,2,4,6.0,3.0,1,,1
2001,9,European Grand Prix,Williams,Ralf Schumacher,Juan Pablo Montoya,25,74,4,2,3.0,6.0,0,,0
2001,10,French Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,32,153,1,3,10.0,4.0,1,,1
2001,10,French Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,29,139,3,1,4.0,10.0,0,,0
2001,10,French Grand Prix,Jordan,Heinz-Harald Frentzen,Jarno Trulli,34,121,8,5,0.0,2.0,0,,0
2001,10,French Grand Prix,Jordan,Jarno Trulli,Heinz-Harald Frentzen,26,70,5,8,2.0,0.0,1,,1
2001,10,French Grand Prix,Prost,Jean Alesi,Luciano Burti,37,193,12,10,0.0,0.0,0,,0
2001,10,French Grand Prix,Prost,Luciano Burti,Jean Alesi,26,10,10,12,0.0,0.0,1,,1
2001,10,French Grand Prix,Sauber,Kimi Räikkönen,Nick Heidfeld,21,9,7,6,0.0,1.0,0,,1
2001,10,French Grand Prix,Sauber,Nick Heidfeld,Kimi Räikkönen,24,25,6,7,1.0,0.0,1,,1
2001,11,British Grand Prix,Arrows,Enrique Bernoldi,Jos Verstappen,22,10,14,10,0.0,0.0,0,,0
2001,11,British Grand Prix,Arrows,Jos Verstappen,Enrique Bernoldi,29,83,10,14,0.0,0.0,1,,1
2001,11,British Grand Prix,Benetton,Giancarlo Fisichella,Jenson Button,28,84,13,15,0.0,0.0,1,,1
2001,11,British Grand Prix,Benetton,Jenson Button,Giancarlo Fisichella,21,27,15,13,0.0,0.0,0,,0
2001,11,British Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,32,154,2,3,6.0,4.0,1,,1
2001,11,British Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,29,140,3,2,4.0,6.0,0,,1
2001,11,British Grand Prix,Jaguar,Eddie Irvine,Pedro de la Rosa,35,123,9,12,0.0,0.0,1,,1
2001,11,British Grand Prix,Jaguar,Pedro de la Rosa,Eddie Irvine,30,37,12,9,0.0,0.0,0,,0
2001,11,British Grand Prix,Sauber,Kimi Räikkönen,Nick Heidfeld,21,10,5,6,2.0,1.0,1,,1
2001,11,British Grand Prix,Sauber,Nick Heidfeld,Kimi Räikkönen,24,26,6,5,1.0,2.0,0,,1
2001,12,German Grand Prix,Arrows,Enrique Bernoldi,Jos Verstappen,22,11,8,9,0.0,0.0,1,,1
2001,12,German Grand Prix,Arrows,Jos Verstappen,Enrique Bernoldi,29,84,9,8,0.0,0.0,0,,1
2001,12,German Grand Prix,BAR,Jacques Villeneuve,Olivier Panis,30,93,3,7,4.0,0.0,1,,1
2001,12,German Grand Prix,BAR,Olivier Panis,Jacques Villeneuve,34,101,7,3,0.0,4.0,0,,0
2001,12,German Grand Prix,Benetton,Giancarlo Fisichella,Jenson Button,28,85,4,5,3.0,2.0,1,,1
2001,12,German Grand Prix,Benetton,Jenson Button,Giancarlo Fisichella,21,28,5,4,2.0,3.0,0,,1
2001,13,Hungarian Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,32,156,1,2,10.0,6.0,1,,1
2001,13,Hungarian Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,29,142,2,1,6.0,10.0,0,,1
2001,13,Hungarian Grand Prix,McLaren,David Coulthard,Mika Häkkinen,30,119,3,5,4.0,2.0,1,,1
2001,13,Hungarian Grand Prix,McLaren,Mika Häkkinen,David Coulthard,32,156,5,3,2.0,4.0,0,,0
2001,13,Hungarian Grand Prix,Sauber,Kimi Räikkönen,Nick Heidfeld,21,12,7,6,0.0,1.0,0,,1
2001,13,Hungarian Grand Prix,Sauber,Nick Heidfeld,Kimi Räikkönen,24,28,6,7,1.0,0.0,1,,1
2001,13,Hungarian Grand Prix,Williams,Juan Pablo Montoya,Ralf Schumacher,25,12,8,4,0.0,3.0,0,,0
2001,13,Hungarian Grand Prix,Williams,Ralf Schumacher,Juan Pablo Montoya,26,78,4,8,3.0,0.0,1,,1
2001,14,Belgian Grand Prix,Arrows,Enrique Bernoldi,Jos Verstappen,22,13,12,10,0.0,0.0,0,,0
2001,14,Belgian Grand Prix,Arrows,Jos Verstappen,Enrique Bernoldi,29,86,10,12,0.0,0.0,1,,1
2001,14,Belgian Grand Prix,BAR,Jacques Villeneuve,Olivier Panis,30,95,8,11,0.0,0.0,1,,1
2001,14,Belgian Grand Prix,BAR,Olivier Panis,Jacques Villeneuve,35,103,11,8,0.0,0.0,0,,0
2001,14,Belgian Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,32,157,1,5,10.0,2.0,1,,1
2001,14,Belgian Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,29,143,5,1,2.0,10.0,0,,0
2001,14,Belgian Grand Prix,McLaren,David Coulthard,Mika Häkkinen,30,120,2,4,6.0,3.0,1,,1
2001,14,Belgian Grand Prix,McLaren,Mika Häkkinen,David Coulthard,32,157,4,2,3.0,6.0,0,,0
2001,15,Italian Grand Prix,BAR,Jacques Villeneuve,Olivier Panis,30,96,6,9,1.0,0.0,1,,1
2001,15,Italian Grand Prix,BAR,Olivier Panis,Jacques Villeneuve,35,104,9,6,0.0,1.0,0,,0
2001,15,Italian Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,32,158,4,2,3.0,6.0,0,,0
2001,15,Italian Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,29,144,2,4,6.0,3.0,1,,1
2001,15,Italian Grand Prix,Sauber,Kimi Räikkönen,Nick Heidfeld,21,14,7,11,0.0,0.0,1,,1
2001,15,Italian Grand Prix,Sauber,Nick Heidfeld,Kimi Räikkönen,24,30,11,7,0.0,0.0,0,,0
2001,15,Italian Grand Prix,Williams,Juan Pablo Montoya,Ralf Schumacher,25,14,1,3,10.0,4.0,1,,1
2001,15,Italian Grand Prix,Williams,Ralf Schumacher,Juan Pablo Montoya,26,80,3,1,4.0,10.0,0,,0
2001,16,United States Grand Prix,Arrows,Enrique Bernoldi,Jos Verstappen,22,15,,,,,,1,
2001,16,United States Grand Prix,Arrows,Jos Verstappen,Enrique Bernoldi,29,88,,,,,,0,
2001,16,United States Grand Prix,BAR,Jacques Villeneuve,Olivier Panis,30,97,,,,,,0,
2001,16,United States Grand Prix,BAR,Olivier Panis,Jacques Villeneuve,35,105,,,,,,1,
2001,16,United States Grand Prix,Benetton,Giancarlo Fisichella,Jenson Button,28,89,8,9,0.0,0.0,1,0,1
2001,16,United States Grand Prix,Benetton,Jenson Button,Giancarlo Fisichella,21,32,9,8,0.0,0.0,0,1,1
2001,16,United States Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,32,159,,,,,,1,
2001,16,United States Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,29,145,,,,,,0,
2001,16,United States Grand Prix,Jaguar,Eddie Irvine,Pedro de la Rosa,35,128,5,12,2.0,0.0,1,1,1
2001,16,United States Grand Prix,Jaguar,Pedro de la Rosa,Eddie Irvine,30,42,12,5,0.0,2.0,0,0,0
2001,16,United States Grand Prix,Jordan,Jarno Trulli,Jean Alesi,27,76,4,7,3.0,0.0,1,1,1
2001,16,United States Grand Prix,Jordan,Jean Alesi,Jarno Trulli,37,199,7,4,0.0,3.0,0,0,0
2001,16,United States Grand Prix,McLaren,David Coulthard,Mika Häkkinen,30,122,3,1,4.0,10.0,0,0,0
2001,16,United States Grand Prix,McLaren,Mika Häkkinen,David Coulthard,33,159,1,3,10.0,4.0,1,1,1
2001,16,United States Grand Prix,Minardi,Alex Yoong,Fernando Alonso,25,1,,,,,,0,
2001,16,United States Grand Prix,Minardi,Fernando Alonso,Alex Yoong,20,15,,,,,,1,
2001,16,United States Grand Prix,Prost,Heinz-Harald Frentzen,Tomáš Enge,34,126,10,14,0.0,0.0,1,1,1
2001,16,United States Grand Prix,Prost,Tomáš Enge,Heinz-Harald Frentzen,25,1,14,10,0.0,0.0,0,0,0
2001,16,United States Grand Prix,Sauber,Kimi Räikkönen,Nick Heidfeld,21,15,,,,,,0,
2001,16,United States Grand Prix,Sauber,Nick Heidfeld,Kimi Räikkönen,24,31,,,,,,1,
2001,16,United States Grand Prix,Williams,Juan Pablo Montoya,Ralf Schumacher,26,15,,,,,,0,
2001,16,United States Grand Prix,Williams,Ralf Schumacher,Juan Pablo Montoya,26,81,,,,,,1,
2001,17,Japanese Grand Prix,Arrows,Enrique Bernoldi,Jos Verstappen,22,16,14,15,0.0,0.0,1,,1
2001,17,Japanese Grand Prix,Arrows,Jos Verstappen,Enrique Bernoldi,29,89,15,14,0.0,0.0,0,,1
2001,17,Japanese Grand Prix,BAR,Jacques Villeneuve,Olivier Panis,30,98,10,13,0.0,0.0,1,,1
2001,17,Japanese Grand Prix,BAR,Olivier Panis,Jacques Villeneuve,35,106,13,10,0.0,0.0,0,,0
2001,17,Japanese Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,32,160,1,5,10.0,2.0,1,,1
2001,17,Japanese Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,29,146,5,1,2.0,10.0,0,,0
2001,17,Japanese Grand Prix,McLaren,David Coulthard,Mika Häkkinen,30,123,3,4,4.0,3.0,1,,1
2001,17,Japanese Grand Prix,McLaren,Mika Häkkinen,David Coulthard,33,160,4,3,3.0,4.0,0,,1
2001,17,Japanese Grand Prix,Minardi,Alex Yoong,Fernando Alonso,25,2,16,11,0.0,0.0,0,,0
2001,17,Japanese Grand Prix,Minardi,Fernando Alonso,Alex Yoong,20,16,11,16,0.0,0.0,1,,1
2001,17,Japanese Grand Prix,Williams,Juan Pablo Montoya,Ralf Schumacher,26,16,2,6,6.0,1.0,1,,1
2001,17,Japanese Grand Prix,Williams,Ralf Schumacher,Juan Pablo Montoya,26,82,6,2,1.0,6.0,0,,0
2002,1,Australian Grand Prix,Jaguar,Eddie Irvine,Pedro de la Rosa,36,130,4,8,3.0,0.0,1,,1
2002,1,Australian Grand Prix,Jaguar,Pedro de la Rosa,Eddie Irvine,31,44,8,4,0.0,3.0,0,,0
2002,1,Australian Grand Prix,Minardi,Alex Yoong,Mark Webber,25,3,7,5,0.0,2.0,0,,0
2002,1,Australian Grand Prix,Minardi,Mark Webber,Alex Yoong,25,0,5,7,2.0,0.0,1,,1
2002,2,Malaysian Grand Prix,Arrows,Enrique Bernoldi,Heinz-Harald Frentzen,23,18,,,,,,0,
2002,2,Malaysian Grand Prix,Arrows,Heinz-Harald Frentzen,Enrique Bernoldi,34,129,,,,,,1,
2002,2,Malaysian Grand Prix,BAR,Jacques Villeneuve,Olivier Panis,30,100,,,,,,1,
2002,2,Malaysian Grand Prix,BAR,Olivier Panis,Jacques Villeneuve,35,108,,,,,,0,
2002,2,Malaysian Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,33,162,,,,,,1,
2002,2,Malaysian Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,29,148,,,,,,0,
2002,2,Malaysian Grand Prix,Jaguar,Eddie Irvine,Pedro de la Rosa,36,131,,,,,,0,
2002,2,Malaysian Grand Prix,Jaguar,Pedro de la Rosa,Eddie Irvine,31,45,,,,,,1,
2002,2,Malaysian Grand Prix,Jordan,Giancarlo Fisichella,Takuma Sato,29,92,13,9,0.0,0.0,0,1,0
2002,2,Malaysian Grand Prix,Jordan,Takuma Sato,Giancarlo Fisichella,25,1,9,13,0.0,0.0,1,0,1
2002,2,Malaysian Grand Prix,McLaren,David Coulthard,Kimi Räikkönen,30,125,,,,,,0,
2002,2,Malaysian Grand Prix,McLaren,Kimi Räikkönen,David Coulthard,22,18,,,,,,1,
2002,2,Malaysian Grand Prix,Minardi,Alex Yoong,Mark Webber,25,4,,,,,,0,
2002,2,Malaysian Grand Prix,Minardi,Mark Webber,Alex Yoong,25,1,,,,,,1,
2002,2,Malaysian Grand Prix,Renault,Jarno Trulli,Jenson Button,27,79,,,,,,0,
2002,2,Malaysian Grand Prix,Renault,Jenson Button,Jarno Trulli,22,35,,,,,,1,
2002,2,Malaysian Grand Prix,Sauber,Felipe Massa,Nick Heidfeld,20,1,6,5,1.0,2.0,0,0,1
2002,2,Malaysian Grand Prix,Sauber,Nick Heidfeld,Felipe Massa,24,34,5,6,2.0,1.0,1,1,1
2002,2,Malaysian Grand Prix,Toyota,Allan McNish,Mika Salo,32,1,7,12,0.0,0.0,1,0,1
2002,2,Malaysian Grand Prix,Toyota,Mika Salo,Allan McNish,35,93,12,7,0.0,0.0,0,1,0
2002,2,Malaysian Grand Prix,Williams,Juan Pablo Montoya,Ralf Schumacher,26,18,2,1,6.0,10.0,0,1,1
2002,2,Malaysian Grand Prix,Williams,Ralf Schumacher,Juan Pablo Montoya,26,84,1,2,10.0,6.0,1,0,1
2002,3,Brazilian Grand Prix,Jaguar,Eddie Irvine,Pedro de la Rosa,36,132,7,8,0.0,0.0,1,,1
2002,3,Brazilian Grand Prix,Jaguar,Pedro de la Rosa,Eddie Irvine,31,46,8,7,0.0,0.0,0,,1
2002,3,Brazilian Grand Prix,Minardi,Alex Yoong,Mark Webber,25,5,13,11,0.0,0.0,0,,0
2002,3,Brazilian Grand Prix,Minardi,Mark Webber,Alex Yoong,25,2,11,13,0.0,0.0,1,,1
2002,3,Brazilian Grand Prix,Williams,Juan Pablo Montoya,Ralf Schumacher,26,19,5,2,2.0,6.0,0,,0
2002,3,Brazilian Grand Prix,Williams,Ralf Schumacher,Juan Pablo Montoya,26,85,2,5,6.0,2.0,1,,1
2002,4,San Marino Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,33,164,1,2,10.0,6.0,1,,1
2002,4,San Marino Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,29,150,2,1,6.0,10.0,0,,1
2002,4,San Marino Grand Prix,Renault,Jarno Trulli,Jenson Button,27,81,9,5,0.0,2.0,0,,0
2002,4,San Marino Grand Prix,Renault,Jenson Button,Jarno Trulli,22,37,5,9,2.0,0.0,1,,1
2002,4,San Marino Grand Prix,Sauber,Felipe Massa,Nick Heidfeld,20,3,8,10,0.0,0.0,1,,1
2002,4,San Marino Grand Prix,Sauber,Nick Heidfeld,Felipe Massa,24,36,10,8,0.0,0.0,0,,0
2002,4,San Marino Grand Prix,Williams,Juan Pablo Montoya,Ralf Schumacher,26,20,4,3,3.0,4.0,0,,1
2002,4,San Marino Grand Prix,Williams,Ralf Schumacher,Juan Pablo Montoya,26,86,3,4,4.0,3.0,1,,1
2002,5,Spanish Grand Prix,Sauber,Felipe Massa,Nick Heidfeld,21,4,5,4,2.0,3.0,0,,1
2002,5,Spanish Grand Prix,Sauber,Nick Heidfeld,Felipe Massa,24,37,4,5,3.0,2.0,1,,1
2002,5,Spanish Grand Prix,Toyota,Allan McNish,Mika Salo,32,4,8,9,0.0,0.0,1,,1
2002,5,Spanish Grand Prix,Toyota,Mika Salo,Allan McNish,35,96,9,8,0.0,0.0,0,,1
2002,6,Austrian Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,33,166,1,2,10.0,6.0,1,,1
2002,6,Austrian Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,29,151,2,1,6.0,10.0,0,,1
2002,6,Austrian Grand Prix,Toyota,Allan McNish,Mika Salo,32,5,9,8,0.0,0.0,0,,1
2002,6,Austrian Grand Prix,Toyota,Mika Salo,Allan McNish,35,97,8,9,0.0,0.0,1,,1
2002,6,Austrian Grand Prix,Williams,Juan Pablo Montoya,Ralf Schumacher,26,22,3,4,4.0,3.0,1,,1
2002,6,Austrian Grand Prix,Williams,Ralf Schumacher,Juan Pablo Montoya,26,88,4,3,3.0,4.0,0,,1
2002,7,Monaco Grand Prix,Arrows,Enrique Bernoldi,Heinz-Harald Frentzen,23,23,12,6,0.0,1.0,0,,0
2002,7,Monaco Grand Prix,Arrows,Heinz-Harald Frentzen,Enrique Bernoldi,35,134,6,12,1.0,0.0,1,,1
2002,7,Monaco Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,33,167,2,7,6.0,0.0,1,,1
2002,7,Monaco Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,30,152,7,2,0.0,6.0,0,,0
2002,7,Monaco Grand Prix,Jaguar,Eddie Irvine,Pedro de la Rosa,36,136,9,10,0.0,0.0,1,,1
2002,7,Monaco Grand Prix,Jaguar,Pedro de la Rosa,Eddie Irvine,31,50,10,9,0.0,0.0,0,,1
2002,8,Canadian Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,33,168,1,3,10.0,4.0,1,,1
2002,8,Canadian Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,30,153,3,1,4.0,10.0,0,,0
2002,8,Canadian Grand Prix,Jordan,Giancarlo Fisichella,Takuma Sato,29,98,5,10,2.0,0.0,1,,1
2002,8,Canadian Grand Prix,Jordan,Takuma Sato,Giancarlo Fisichella,25,7,10,5,0.0,2.0,0,,0
2002,8,Canadian Grand Prix,McLaren,David Coulthard,Kimi Räikkönen,31,131,2,4,6.0,3.0,1,,1
2002,8,Canadian Grand Prix,McLaren,Kimi Räikkönen,David Coulthard,22,24,4,2,3.0,6.0,0,,0
2002,8,Canadian Grand Prix,Minardi,Alex Yoong,Mark Webber,25,8,14,11,0.0,0.0,0,,0
2002,8,Canadian Grand Prix,Minardi,Mark Webber,Alex Yoong,25,6,11,14,0.0,0.0,1,,1
2002,8,Canadian Grand Prix,Sauber,Felipe Massa,Nick Heidfeld,21,7,9,12,0.0,0.0,1,,1
2002,8,Canadian Grand Prix,Sauber,Nick Heidfeld,Felipe Massa,25,40,12,9,0.0,0.0,0,,0
2002,9,European Grand Prix,Arrows,Enrique Bernoldi,Heinz-Harald Frentzen,23,25,11,13,0.0,0.0,1,,1
2002,9,European Grand Prix,Arrows,Heinz-Harald Frentzen,Enrique Bernoldi,35,136,13,11,0.0,0.0,0,,0
2002,9,European Grand Prix,BAR,Jacques Villeneuve,Olivier Panis,31,107,12,9,0.0,0.0,0,,0
2002,9,European Grand Prix,BAR,Olivier Panis,Jacques Villeneuve,35,115,9,12,0.0,0.0,1,,1
2002,9,European Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,33,169,2,1,6.0,10.0,0,,1
2002,9,European Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,30,154,1,2,10.0,6.0,1,,1
2002,9,European Grand Prix,Renault,Jarno Trulli,Jenson Button,27,86,8,5,0.0,2.0,0,,0
2002,9,European Grand Prix,Renault,Jenson Button,Jarno Trulli,22,42,5,8,2.0,0.0,1,,1
2002,9,European Grand Prix,Sauber,Felipe Massa,Nick Heidfeld,21,8,6,7,1.0,0.0,1,,1
2002,9,European Grand Prix,Sauber,Nick Heidfeld,Felipe Massa,25,41,7,6,0.0,1.0,0,,1
2002,10,British Grand Prix,BAR,Jacques Villeneuve,Olivier Panis,31,108,4,5,3.0,2.0,1,,1
2002,10,British Grand Prix,BAR,Olivier Panis,Jacques Villeneuve,35,116,5,4,2.0,3.0,0,,1
2002,10,British Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,33,170,1,2,10.0,6.0,1,,1
2002,10,British Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,30,155,2,1,6.0,10.0,0,,1
2002,10,British Grand Prix,Sauber,Felipe Massa,Nick Heidfeld,21,9,9,6,0.0,1.0,0,,0
2002,10,British Grand Prix,Sauber,Nick Heidfeld,Felipe Massa,25,42,6,9,1.0,0.0,1,,1
2002,10,British Grand Prix,Williams,Juan Pablo Montoya,Ralf Schumacher,26,26,3,8,4.0,0.0,1,,1
2002,10,British Grand Prix,Williams,Ralf Schumacher,Juan Pablo Montoya,27,92,8,3,0.0,4.0,0,,0
2002,11,French Grand Prix,McLaren,David Coulthard,Kimi Räikkönen,31,134,3,2,4.0,6.0,0,,1
2002,11,French Grand Prix,McLaren,Kimi Räikkönen,David Coulthard,22,27,2,3,6.0,4.0,1,,1
2002,11,French Grand Prix,Minardi,Alex Yoong,Mark Webber,26,10,10,8,0.0,0.0,0,,0
2002,11,French Grand Prix,Minardi,Mark Webber,Alex Yoong,25,9,8,10,0.0,0.0,1,,1
2002,11,French Grand Prix,Williams,Juan Pablo Montoya,Ralf Schumacher,26,27,4,5,3.0,2.0,1,,1
2002,11,French Grand Prix,Williams,Ralf Schumacher,Juan Pablo Montoya,27,93,5,4,2.0,3.0,0,,1
2002,12,German Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,33,172,1,4,10.0,3.0,1,,1
2002,12,German Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,30,156,4,1,3.0,10.0,0,,0
2002,12,German Grand Prix,Sauber,Felipe Massa,Nick Heidfeld,21,11,7,6,0.0,1.0,0,,1
2002,12,German Grand Prix,Sauber,Nick Heidfeld,Felipe Massa,25,44,6,7,1.0,0.0,1,,1
2002,12,German Grand Prix,Williams,Juan Pablo Montoya,Ralf Schumacher,26,28,2,3,6.0,4.0,1,,1
2002,12,German Grand Prix,Williams,Ralf Schumacher,Juan Pablo Montoya,27,94,3,2,4.0,6.0,0,,1
2002,13,Hungarian Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,33,173,2,1,6.0,10.0,0,,1
2002,13,Hungarian Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,30,157,1,2,10.0,6.0,1,,1
2002,13,Hungarian Grand Prix,Jordan,Giancarlo Fisichella,Takuma Sato,29,103,6,10,1.0,0.0,1,,1
2002,13,Hungarian Grand Prix,Jordan,Takuma Sato,Giancarlo Fisichella,25,12,10,6,0.0,1.0,0,,0
2002,13,Hungarian Grand Prix,McLaren,David Coulthard,Kimi Räikkönen,31,136,5,4,2.0,3.0,0,,1
2002,13,Hungarian Grand Prix,McLaren,Kimi Räikkönen,David Coulthard,22,29,4,5,3.0,2.0,1,,1
2002,13,Hungarian Grand Prix,Sauber,Felipe Massa,Nick Heidfeld,21,12,7,9,0.0,0.0,1,,1
2002,13,Hungarian Grand Prix,Sauber,Nick Heidfeld,Felipe Massa,25,45,9,7,0.0,0.0,0,,0
2002,13,Hungarian Grand Prix,Toyota,Allan McNish,Mika Salo,32,12,14,15,0.0,0.0,1,,1
2002,13,Hungarian Grand Prix,Toyota,Mika Salo,Allan McNish,35,104,15,14,0.0,0.0,0,,1
2002,13,Hungarian Grand Prix,Williams,Juan Pablo Montoya,Ralf Schumacher,26,29,11,3,0.0,4.0,0,,0
2002,13,Hungarian Grand Prix,Williams,Ralf Schumacher,Juan Pablo Montoya,27,95,3,11,4.0,0.0,1,,1
2002,14,Belgian Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,33,174,1,2,10.0,6.0,1,,1
2002,14,Belgian Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,30,158,2,1,6.0,10.0,0,,1
2002,14,Belgian Grand Prix,Toyota,Allan McNish,Mika Salo,32,13,9,7,0.0,0.0,0,,0
2002,14,Belgian Grand Prix,Toyota,Mika Salo,Allan McNish,35,105,7,9,0.0,0.0,1,,1
2002,14,Belgian Grand Prix,Williams,Juan Pablo Montoya,Ralf Schumacher,26,30,3,5,4.0,2.0,1,,1
2002,14,Belgian Grand Prix,Williams,Ralf Schumacher,Juan Pablo Montoya,27,96,5,3,2.0,4.0,0,,0
2002,15,Italian Grand Prix,BAR,Jacques Villeneuve,Olivier Panis,31,113,9,6,0.0,1.0,0,,0
2002,15,Italian Grand Prix,BAR,Olivier Panis,Jacques Villeneuve,36,121,6,9,1.0,0.0,1,,1
2002,15,Italian Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,33,175,2,1,6.0,10.0,0,,1
2002,15,Italian Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,30,159,1,2,10.0,6.0,1,,1
2002,15,Italian Grand Prix,Jordan,Giancarlo Fisichella,Takuma Sato,29,105,8,12,0.0,0.0,1,,1
2002,15,Italian Grand Prix,Jordan,Takuma Sato,Giancarlo Fisichella,25,14,12,8,0.0,0.0,0,,0
2002,15,Italian Grand Prix,Renault,Jarno Trulli,Jenson Button,28,92,4,5,3.0,2.0,1,,1
2002,15,Italian Grand Prix,Renault,Jenson Button,Jarno Trulli,22,48,5,4,2.0,3.0,0,,1
2002,16,United States Grand Prix,BAR,Jacques Villeneuve,Olivier Panis,31,114,6,12,1.0,0.0,1,,1
2002,16,United States Grand Prix,BAR,Olivier Panis,Jacques Villeneuve,36,122,12,6,0.0,1.0,0,,0
2002,16,United States Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,33,176,2,1,6.0,10.0,0,,1
2002,16,United States Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,30,160,1,2,10.0,6.0,1,,1
2002,16,United States Grand Prix,Jordan,Giancarlo Fisichella,Takuma Sato,29,106,7,11,0.0,0.0,1,,1
2002,16,United States Grand Prix,Jordan,Takuma Sato,Giancarlo Fisichella,25,15,11,7,0.0,0.0,0,,0
2002,16,United States Grand Prix,Renault,Jarno Trulli,Jenson Button,28,93,5,8,2.0,0.0,1,,1
2002,16,United States Grand Prix,Renault,Jenson Button,Jarno Trulli,22,49,8,5,0.0,2.0,0,,0
2002,16,United States Grand Prix,Sauber,Heinz-Harald Frentzen,Nick Heidfeld,35,139,13,9,0.0,0.0,0,,0
2002,16,United States Grand Prix,Sauber,Nick Heidfeld,Heinz-Harald Frentzen,25,48,9,13,0.0,0.0,1,,1
2002,16,United States Grand Prix,Toyota,Allan McNish,Mika Salo,32,15,15,14,0.0,0.0,0,,1
2002,16,United States Grand Prix,Toyota,Mika Salo,Allan McNish,35,107,14,15,0.0,0.0,1,,1
2002,16,United States Grand Prix,Williams,Juan Pablo Montoya,Ralf Schumacher,27,32,4,16,3.0,0.0,1,,1
2002,16,United States Grand Prix,Williams,Ralf Schumacher,Juan Pablo Montoya,27,98,16,4,0.0,3.0,0,,0
2002,17,Japanese Grand Prix,BAR,Jacques Villeneuve,Olivier Panis,31,115,,,,,,1,
2002,17,Japanese Grand Prix,BAR,Olivier Panis,Jacques Villeneuve,36,123,,,,,,0,
2002,17,Japanese Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,33,177,1,2,10.0,6.0,1,1,1
2002,17,Japanese Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,30,161,2,1,6.0,10.0,0,0,1
2002,17,Japanese Grand Prix,Jaguar,Eddie Irvine,Pedro de la Rosa,36,146,,,,,,1,
2002,17,Japanese Grand Prix,Jaguar,Pedro de la Rosa,Eddie Irvine,31,60,,,,,,0,
2002,17,Japanese Grand Prix,Jordan,Giancarlo Fisichella,Takuma Sato,29,107,,,,,,0,
2002,17,Japanese Grand Prix,Jordan,Takuma Sato,Giancarlo Fisichella,25,16,,,,,,1,
2002,17,Japanese Grand Prix,McLaren,David Coulthard,Kimi Räikkönen,31,140,,,,,,1,
2002,17,Japanese Grand Prix,McLaren,Kimi Räikkönen,David Coulthard,22,33,,,,,,0,
2002,17,Japanese Grand Prix,Minardi,Alex Yoong,Mark Webber,26,13,,,,,,0,
2002,17,Japanese Grand Prix,Minardi,Mark Webber,Alex Yoong,26,15,,,,,,1,
2002,17,Japanese Grand Prix,Renault,Jarno Trulli,Jenson Button,28,94,,,,,,0,
2002,17,Japanese Grand Prix,Renault,Jenson Button,Jarno Trulli,22,50,,,,,,1,
2002,17,Japanese Grand Prix,Sauber,Felipe Massa,Nick Heidfeld,21,15,,,,,,0,
2002,17,Japanese Grand Prix,Sauber,Nick Heidfeld,Felipe Massa,25,49,,,,,,1,
2002,17,Japanese Grand Prix,Toyota,Allan McNish,Mika Salo,32,16,,,,,,0,
2002,17,Japanese Grand Prix,Toyota,Mika Salo,Allan McNish,35,108,,,,,,1,
2002,17,Japanese Grand Prix,Williams,Juan Pablo Montoya,Ralf Schumacher,27,33,,,,,,0,
2002,17,Japanese Grand Prix,Williams,Ralf Schumacher,Juan Pablo Montoya,27,99,,,,,,1,
2003,1,Australian Grand Prix,BAR,Jacques Villeneuve,Jenson Button,31,116,9,10,0.0,0.0,1,1,1
2003,1,Australian Grand Prix,BAR,Jenson Button,Jacques Villeneuve,23,51,10,9,0.0,0.0,0,0,1
2003,1,Australian Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,34,178,,,,,,1,
2003,1,Australian Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,30,162,,,,,,0,
2003,1,Australian Grand Prix,Jaguar,Antônio Pizzonia,Mark Webber,22,0,,,,,,0,
2003,1,Australian Grand Prix,Jaguar,Mark Webber,Antônio Pizzonia,26,16,,,,,,1,
2003,1,Australian Grand Prix,Jordan,Giancarlo Fisichella,Ralph Firman,30,108,,,,,,1,
2003,1,Australian Grand Prix,Jordan,Ralph Firman,Giancarlo Fisichella,27,0,,,,,,0,
2003,1,Australian Grand Prix,McLaren,David Coulthard,Kimi Räikkönen,31,141,1,3,10.0,6.0,1,1,1
2003,1,Australian Grand Prix,McLaren,Kimi Räikkönen,David Coulthard,23,34,3,1,6.0,10.0,0,0,0
2003,1,Australian Grand Prix,Renault,Fernando Alonso,Jarno Trulli,21,17,7,5,2.0,4.0,0,1,0
2003,1,Australian Grand Prix,Renault,Jarno Trulli,Fernando Alonso,28,95,5,7,4.0,2.0,1,0,1
2003,1,Australian Grand Prix,Sauber,Heinz-Harald Frentzen,Nick Heidfeld,35,140,,,,,,1,
2003,1,Australian Grand Prix,Sauber,Nick Heidfeld,Heinz-Harald Frentzen,25,50,,,,,,0,
2003,1,Australian Grand Prix,Toyota,Cristiano da Matta,Olivier Panis,29,0,,,,,,0,
2003,1,Australian Grand Prix,Toyota,Olivier Panis,Cristiano da Matta,36,124,,,,,,1,
2003,1,Australian Grand Prix,Williams,Juan Pablo Montoya,Ralf Schumacher,27,34,2,8,8.0,1.0,1,1,1
2003,1,Australian Grand Prix,Williams,Ralf Schumacher,Juan Pablo Montoya,27,100,8,2,1.0,8.0,0,0,0
2003,2,Malaysian Grand Prix,BAR,Jacques Villeneuve,Jenson Button,31,117,,,,,,0,
2003,2,Malaysian Grand Prix,BAR,Jenson Button,Jacques Villeneuve,23,52,,,,,,1,
2003,2,Malaysian Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,34,179,6,2,3.0,8.0,0,1,0
2003,2,Malaysian Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,30,163,2,6,8.0,3.0,1,0,1
2003,2,Malaysian Grand Prix,Jaguar,Antônio Pizzonia,Mark Webber,22,1,,,,,,1,
2003,2,Malaysian Grand Prix,Jaguar,Mark Webber,Antônio Pizzonia,26,17,,,,,,0,
2003,2,Malaysian Grand Prix,Jordan,Giancarlo Fisichella,Ralph Firman,30,109,,,,,,1,
2003,2,Malaysian Grand Prix,Jordan,Ralph Firman,Giancarlo Fisichella,27,1,,,,,,0,
2003,2,Malaysian Grand Prix,McLaren,David Coulthard,Kimi Räikkönen,31,142,,,,,,1,
2003,2,Malaysian Grand Prix,McLaren,Kimi Räikkönen,David Coulthard,23,35,,,,,,0,
2003,2,Malaysian Grand Prix,Minardi,Jos Verstappen,Justin Wilson,31,91,,,,,,1,
2003,2,Malaysian Grand Prix,Minardi,Justin Wilson,Jos Verstappen,24,1,,,,,,0,
2003,2,Malaysian Grand Prix,Renault,Fernando Alonso,Jarno Trulli,21,18,3,5,6.0,4.0,1,1,1
2003,2,Malaysian Grand Prix,Renault,Jarno Trulli,Fernando Alonso,28,96,5,3,4.0,6.0,0,0,0
2003,2,Malaysian Grand Prix,Sauber,Heinz-Harald Frentzen,Nick Heidfeld,35,141,9,8,0.0,1.0,0,0,1
2003,2,Malaysian Grand Prix,Sauber,Nick Heidfeld,Heinz-Harald Frentzen,25,51,8,9,1.0,0.0,1,1,1
2003,2,Malaysian Grand Prix,Toyota,Cristiano da Matta,Olivier Panis,29,1,,,,,,0,
2003,2,Malaysian Grand Prix,Toyota,Olivier Panis,Cristiano da Matta,36,125,,,,,,1,
2003,2,Malaysian Grand Prix,Williams,Juan Pablo Montoya,Ralf Schumacher,27,35,12,4,0.0,5.0,0,1,0
2003,2,Malaysian Grand Prix,Williams,Ralf Schumacher,Juan Pablo Montoya,27,101,4,12,5.0,0.0,1,0,1
2003,3,Brazilian Grand Prix,BAR,Jacques Villeneuve,Jenson Button,31,118,,,,,,0,
2003,3,Brazilian Grand Prix,BAR,Jenson Button,Jacques Villeneuve,23,53,,,,,,1,
2003,3,Brazilian Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,34,180,,,,,,0,
2003,3,Brazilian Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,30,164,,,,,,1,
2003,3,Brazilian Grand Prix,Jaguar,Antônio Pizzonia,Mark Webber,22,2,,,,,,0,
2003,3,Brazilian Grand Prix,Jaguar,Mark Webber,Antônio Pizzonia,26,18,,,,,,1,
2003,3,Brazilian Grand Prix,Jordan,Giancarlo Fisichella,Ralph Firman,30,110,,,,,,1,
2003,3,Brazilian Grand Prix,Jordan,Ralph Firman,Giancarlo Fisichella,27,2,,,,,,0,
2003,3,Brazilian Grand Prix,McLaren,David Coulthard,Kimi Räikkönen,32,143,4,2,5.0,8.0,0,1,0
2003,3,Brazilian Grand Prix,McLaren,Kimi Räikkönen,David Coulthard,23,36,2,4,8.0,5.0,1,0,1
2003,3,Brazilian Grand Prix,Minardi,Jos Verstappen,Justin Wilson,31,92,,,,,,1,
2003,3,Brazilian Grand Prix,Minardi,Justin Wilson,Jos Verstappen,24,2,,,,,,0,
2003,3,Brazilian Grand Prix,Renault,Fernando Alonso,Jarno Trulli,21,19,3,8,6.0,1.0,1,0,1
2003,3,Brazilian Grand Prix,Renault,Jarno Trulli,Fernando Alonso,28,97,8,3,1.0,6.0,0,1,0
2003,3,Brazilian Grand Prix,Sauber,Heinz-Harald Frentzen,Nick Heidfeld,35,142,,,,,,0,
2003,3,Brazilian Grand Prix,Sauber,Nick Heidfeld,Heinz-Harald Frentzen,25,52,,,,,,1,
2003,3,Brazilian Grand Prix,Toyota,Cristiano da Matta,Olivier Panis,29,2,,,,,,0,
2003,3,Brazilian Grand Prix,Toyota,Olivier Panis,Cristiano da Matta,36,126,,,,,,1,
2003,3,Brazilian Grand Prix,Williams,Juan Pablo Montoya,Ralf Schumacher,27,36,,,,,,0,
2003,3,Brazilian Grand Prix,Williams,Ralf Schumacher,Juan Pablo Montoya,27,102,,,,,,1,
2003,4,San Marino Grand Prix,BAR,Jacques Villeneuve,Jenson Button,32,119,,,,,,1,
2003,4,San Marino Grand Prix,BAR,Jenson Button,Jacques Villeneuve,23,54,,,,,,0,
2003,4,San Marino Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,34,181,1,3,10.0,6.0,1,1,1
2003,4,San Marino Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,30,165,3,1,6.0,10.0,0,0,0
2003,4,San Marino Grand Prix,Jaguar,Antônio Pizzonia,Mark Webber,22,3,,,,,,0,
2003,4,San Marino Grand Prix,Jaguar,Mark Webber,Antônio Pizzonia,26,19,,,,,,1,
2003,4,San Marino Grand Prix,Jordan,Giancarlo Fisichella,Ralph Firman,30,111,,,,,,1,
2003,4,San Marino Grand Prix,Jordan,Ralph Firman,Giancarlo Fisichella,27,3,,,,,,0,
2003,4,San Marino Grand Prix,McLaren,David Coulthard,Kimi Räikkönen,32,144,5,2,4.0,8.0,0,0,0
2003,4,San Marino Grand Prix,McLaren,Kimi Räikkönen,David Coulthard,23,37,2,5,8.0,4.0,1,1,1
2003,4,San Marino Grand Prix,Renault,Fernando Alonso,Jarno Trulli,21,20,6,13,3.0,0.0,1,1,1
2003,4,San Marino Grand Prix,Renault,Jarno Trulli,Fernando Alonso,28,98,13,6,0.0,3.0,0,0,0
2003,4,San Marino Grand Prix,Sauber,Heinz-Harald Frentzen,Nick Heidfeld,35,143,11,10,0.0,0.0,0,0,1
2003,4,San Marino Grand Prix,Sauber,Nick Heidfeld,Heinz-Harald Frentzen,25,53,10,11,0.0,0.0,1,1,1
2003,4,San Marino Grand Prix,Toyota,Cristiano da Matta,Olivier Panis,29,3,12,9,0.0,0.0,0,0,0
2003,4,San Marino Grand Prix,Toyota,Olivier Panis,Cristiano da Matta,36,127,9,12,0.0,0.0,1,1,1
2003,4,San Marino Grand Prix,Williams,Juan Pablo Montoya,Ralf Schumacher,27,37,7,4,2.0,5.0,0,0,0
2003,4,San Marino Grand Prix,Williams,Ralf Schumacher,Juan Pablo Montoya,27,103,4,7,5.0,2.0,1,1,1
2003,5,Spanish Grand Prix,BAR,Jacques Villeneuve,Jenson Button,32,120,,,,,,0,
2003,5,Spanish Grand Prix,BAR,Jenson Button,Jacques Villeneuve,23,55,,,,,,1,
2003,5,Spanish Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,34,182,1,3,10.0,6.0,1,1,1
2003,5,Spanish Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,30,166,3,1,6.0,10.0,0,0,0
2003,5,Spanish Grand Prix,Jaguar,Antônio Pizzonia,Mark Webber,22,4,,,,,,0,
2003,5,Spanish Grand Prix,Jaguar,Mark Webber,Antônio Pizzonia,26,20,,,,,,1,
2003,5,Spanish Grand Prix,Jordan,Giancarlo Fisichella,Ralph Firman,30,112,,,,,,0,
2003,5,Spanish Grand Prix,Jordan,Ralph Firman,Giancarlo Fisichella,27,4,,,,,,1,
2003,5,Spanish Grand Prix,Minardi,Jos Verstappen,Justin Wilson,31,94,12,11,0.0,0.0,0,0,1
2003,5,Spanish Grand Prix,Minardi,Justin Wilson,Jos Verstappen,24,4,11,12,0.0,0.0,1,1,1
2003,5,Spanish Grand Prix,Renault,Fernando Alonso,Jarno Trulli,21,21,,,,,,1,
2003,5,Spanish Grand Prix,Renault,Jarno Trulli,Fernando Alonso,28,99,,,,,,0,
2003,5,Spanish Grand Prix,Sauber,Heinz-Harald Frentzen,Nick Heidfeld,35,144,,,,,,1,
2003,5,Spanish Grand Prix,Sauber,Nick Heidfeld,Heinz-Harald Frentzen,25,54,,,,,,0,
2003,5,Spanish Grand Prix,Toyota,Cristiano da Matta,Olivier Panis,29,4,,,,,,0,
2003,5,Spanish Grand Prix,Toyota,Olivier Panis,Cristiano da Matta,36,128,,,,,,1,
2003,5,Spanish Grand Prix,Williams,Juan Pablo Montoya,Ralf Schumacher,27,38,4,5,5.0,4.0,1,0,1
2003,5,Spanish Grand Prix,Williams,Ralf Schumacher,Juan Pablo Montoya,27,104,5,4,4.0,5.0,0,1,1
2003,6,Austrian Grand Prix,BAR,Jacques Villeneuve,Jenson Button,32,121,12,4,0.0,5.0,0,0,0
2003,6,Austrian Grand Prix,BAR,Jenson Button,Jacques Villeneuve,23,56,4,12,5.0,0.0,1,1,1
2003,6,Austrian Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,34,183,1,3,10.0,6.0,1,1,1
2003,6,Austrian Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,30,167,3,1,6.0,10.0,0,0,0
2003,6,Austrian Grand Prix,Jaguar,Antônio Pizzonia,Mark Webber,22,5,9,7,0.0,2.0,0,1,0
2003,6,Austrian Grand Prix,Jaguar,Mark Webber,Antônio Pizzonia,26,21,7,9,2.0,0.0,1,0,1
2003,6,Austrian Grand Prix,Jordan,Giancarlo Fisichella,Ralph Firman,30,113,,,,,,1,
2003,6,Austrian Grand Prix,Jordan,Ralph Firman,Giancarlo Fisichella,27,5,,,,,,0,
2003,6,Austrian Grand Prix,McLaren,David Coulthard,Kimi Räikkönen,32,146,5,2,4.0,8.0,0,0,0
2003,6,Austrian Grand Prix,McLaren,Kimi Räikkönen,David Coulthard,23,39,2,5,8.0,4.0,1,1,1
2003,6,Austrian Grand Prix,Renault,Fernando Alonso,Jarno Trulli,21,22,,,,,,0,
2003,6,Austrian Grand Prix,Renault,Jarno Trulli,Fernando Alonso,28,100,,,,,,1,
2003,6,Austrian Grand Prix,Sauber,Heinz-Harald Frentzen,Nick Heidfeld,36,145,,,,,,0,
2003,6,Austrian Grand Prix,Sauber,Nick Heidfeld,Heinz-Harald Frentzen,26,55,,,,,,1,
2003,6,Austrian Grand Prix,Toyota,Cristiano da Matta,Olivier Panis,29,5,,,,,,0,
2003,6,Austrian Grand Prix,Toyota,Olivier Panis,Cristiano da Matta,36,129,,,,,,1,
2003,6,Austrian Grand Prix,Williams,Juan Pablo Montoya,Ralf Schumacher,27,39,,,,,,1,
2003,6,Austrian Grand Prix,Williams,Ralf Schumacher,Juan Pablo Montoya,27,105,,,,,,0,
2003,7,Monaco Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,34,184,3,8,6.0,1.0,1,1,1
2003,7,Monaco Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,31,168,8,3,1.0,6.0,0,0,0
2003,7,Monaco Grand Prix,Jaguar,Antônio Pizzonia,Mark Webber,22,6,,,,,,0,
2003,7,Monaco Grand Prix,Jaguar,Mark Webber,Antônio Pizzonia,26,22,,,,,,1,
2003,7,Monaco Grand Prix,Jordan,Giancarlo Fisichella,Ralph Firman,30,114,10,12,0.0,0.0,1,1,1
2003,7,Monaco Grand Prix,Jordan,Ralph Firman,Giancarlo Fisichella,28,6,12,10,0.0,0.0,0,0,0
2003,7,Monaco Grand Prix,McLaren,David Coulthard,Kimi Räikkönen,32,147,7,2,2.0,8.0,0,0,0
2003,7,Monaco Grand Prix,McLaren,Kimi Räikkönen,David Coulthard,23,40,2,7,8.0,2.0,1,1,1
2003,7,Monaco Grand Prix,Minardi,Jos Verstappen,Justin Wilson,31,96,,,,,,1,
2003,7,Monaco Grand Prix,Minardi,Justin Wilson,Jos Verstappen,24,6,,,,,,0,
2003,7,Monaco Grand Prix,Renault,Fernando Alonso,Jarno Trulli,21,23,5,6,4.0,3.0,1,0,1
2003,7,Monaco Grand Prix,Renault,Jarno Trulli,Fernando Alonso,28,101,6,5,3.0,4.0,0,1,1
2003,7,Monaco Grand Prix,Sauber,Heinz-Harald Frentzen,Nick Heidfeld,36,145,,,,,,0,
2003,7,Monaco Grand Prix,Sauber,Nick Heidfeld,Heinz-Harald Frentzen,26,56,,,,,,1,
2003,7,Monaco Grand Prix,Toyota,Cristiano da Matta,Olivier Panis,29,6,9,13,0.0,0.0,1,1,1
2003,7,Monaco Grand Prix,Toyota,Olivier Panis,Cristiano da Matta,36,130,13,9,0.0,0.0,0,0,0
2003,7,Monaco Grand Prix,Williams,Juan Pablo Montoya,Ralf Schumacher,27,40,1,4,10.0,5.0,1,0,1
2003,7,Monaco Grand Prix,Williams,Ralf Schumacher,Juan Pablo Montoya,27,106,4,1,5.0,10.0,0,1,0
2003,8,Canadian Grand Prix,BAR,Jacques Villeneuve,Jenson Button,32,123,,,,,,1,
2003,8,Canadian Grand Prix,BAR,Jenson Button,Jacques Villeneuve,23,57,,,,,,0,
2003,8,Canadian Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,34,185,1,5,10.0,4.0,1,1,1
2003,8,Canadian Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,31,169,5,1,4.0,10.0,0,0,0
2003,8,Canadian Grand Prix,Jaguar,Antônio Pizzonia,Mark Webber,22,7,10,7,0.0,2.0,0,0,0
2003,8,Canadian Grand Prix,Jaguar,Mark Webber,Antônio Pizzonia,26,23,7,10,2.0,0.0,1,1,1
2003,8,Canadian Grand Prix,Jordan,Giancarlo Fisichella,Ralph Firman,30,115,,,,,,1,
2003,8,Canadian Grand Prix,Jordan,Ralph Firman,Giancarlo Fisichella,28,7,,,,,,0,
2003,8,Canadian Grand Prix,Minardi,Jos Verstappen,Justin Wilson,31,97,,,,,,1,
2003,8,Canadian Grand Prix,Minardi,Justin Wilson,Jos Verstappen,24,7,,,,,,0,
2003,8,Canadian Grand Prix,Renault,Fernando Alonso,Jarno Trulli,21,24,,,,,,1,
2003,8,Canadian Grand Prix,Renault,Jarno Trulli,Fernando Alonso,28,102,,,,,,0,
2003,8,Canadian Grand Prix,Sauber,Heinz-Harald Frentzen,Nick Heidfeld,36,146,,,,,,1,
2003,8,Canadian Grand Prix,Sauber,Nick Heidfeld,Heinz-Harald Frentzen,26,57,,,,,,0,
2003,8,Canadian Grand Prix,Toyota,Cristiano da Matta,Olivier Panis,29,7,11,8,0.0,1.0,0,0,0
2003,8,Canadian Grand Prix,Toyota,Olivier Panis,Cristiano da Matta,36,131,8,11,1.0,0.0,1,1,1
2003,8,Canadian Grand Prix,Williams,Juan Pablo Montoya,Ralf Schumacher,27,41,3,2,6.0,8.0,0,0,1
2003,8,Canadian Grand Prix,Williams,Ralf Schumacher,Juan Pablo Montoya,27,107,2,3,8.0,6.0,1,1,1
2003,9,European Grand Prix,BAR,Jacques Villeneuve,Jenson Button,32,124,,,,,,0,
2003,9,European Grand Prix,BAR,Jenson Button,Jacques Villeneuve,23,58,,,,,,1,
2003,9,European Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,34,186,5,3,4.0,6.0,0,1,0
2003,9,European Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,31,170,3,5,6.0,4.0,1,0,1
2003,9,European Grand Prix,Jaguar,Antônio Pizzonia,Mark Webber,22,8,10,6,0.0,3.0,0,0,0
2003,9,European Grand Prix,Jaguar,Mark Webber,Antônio Pizzonia,26,24,6,10,3.0,0.0,1,1,1
2003,9,European Grand Prix,Jordan,Giancarlo Fisichella,Ralph Firman,30,116,12,11,0.0,0.0,0,1,1
2003,9,European Grand Prix,Jordan,Ralph Firman,Giancarlo Fisichella,28,8,11,12,0.0,0.0,1,0,1
2003,9,European Grand Prix,McLaren,David Coulthard,Kimi Räikkönen,32,149,,,,,,0,
2003,9,European Grand Prix,McLaren,Kimi Räikkönen,David Coulthard,23,42,,,,,,1,
2003,9,European Grand Prix,Minardi,Jos Verstappen,Justin Wilson,31,98,14,13,0.0,0.0,0,1,1
2003,9,European Grand Prix,Minardi,Justin Wilson,Jos Verstappen,24,8,13,14,0.0,0.0,1,0,1
2003,9,European Grand Prix,Renault,Fernando Alonso,Jarno Trulli,21,25,,,,,,0,
2003,9,European Grand Prix,Renault,Jarno Trulli,Fernando Alonso,28,103,,,,,,1,
2003,9,European Grand Prix,Sauber,Heinz-Harald Frentzen,Nick Heidfeld,36,147,9,8,0.0,1.0,0,,1
2003,9,European Grand Prix,Sauber,Nick Heidfeld,Heinz-Harald Frentzen,26,58,8,9,1.0,0.0,1,,1
2003,9,European Grand Prix,Toyota,Cristiano da Matta,Olivier Panis,29,8,,,,,,0,
2003,9,European Grand Prix,Toyota,Olivier Panis,Cristiano da Matta,36,132,,,,,,1,
2003,9,European Grand Prix,Williams,Juan Pablo Montoya,Ralf Schumacher,27,42,2,1,8.0,10.0,0,0,1
2003,9,European Grand Prix,Williams,Ralf Schumacher,Juan Pablo Montoya,27,108,1,2,10.0,8.0,1,1,1
2003,10,French Grand Prix,BAR,Jacques Villeneuve,Jenson Button,32,125,,,,,,1,
2003,10,French Grand Prix,BAR,Jenson Button,Jacques Villeneuve,23,59,,,,,,0,
2003,10,French Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,34,187,3,7,6.0,2.0,1,1,1
2003,10,French Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,31,171,7,3,2.0,6.0,0,0,0
2003,10,French Grand Prix,Jaguar,Antônio Pizzonia,Mark Webber,22,9,10,6,0.0,3.0,0,0,0
2003,10,French Grand Prix,Jaguar,Mark Webber,Antônio Pizzonia,26,25,6,10,3.0,0.0,1,1,1
2003,10,French Grand Prix,Jordan,Giancarlo Fisichella,Ralph Firman,30,117,,,,,,1,
2003,10,French Grand Prix,Jordan,Ralph Firman,Giancarlo Fisichella,28,9,,,,,,0,
2003,10,French Grand Prix,McLaren,David Coulthard,Kimi Räikkönen,32,150,5,4,4.0,5.0,0,0,1
2003,10,French Grand Prix,McLaren,Kimi Räikkönen,David Coulthard,23,43,4,5,5.0,4.0,1,1,1
2003,10,French Grand Prix,Minardi,Jos Verstappen,Justin Wilson,31,99,16,14,0.0,0.0,0,1,0
2003,10,French Grand Prix,Minardi,Justin Wilson,Jos Verstappen,24,9,14,16,0.0,0.0,1,0,1
2003,10,French Grand Prix,Renault,Fernando Alonso,Jarno Trulli,21,26,,,,,,0,
2003,10,French Grand Prix,Renault,Jarno Trulli,Fernando Alonso,28,104,,,,,,1,
2003,10,French Grand Prix,Sauber,Heinz-Harald Frentzen,Nick Heidfeld,36,148,12,13,0.0,0.0,1,0,1
2003,10,French Grand Prix,Sauber,Nick Heidfeld,Heinz-Harald Frentzen,26,59,13,12,0.0,0.0,0,1,1
2003,10,French Grand Prix,Toyota,Cristiano da Matta,Olivier Panis,29,9,11,8,0.0,1.0,0,0,0
2003,10,French Grand Prix,Toyota,Olivier Panis,Cristiano da Matta,36,133,8,11,1.0,0.0,1,1,1
2003,10,French Grand Prix,Williams,Juan Pablo Montoya,Ralf Schumacher,27,43,2,1,8.0,10.0,0,0,1
2003,10,French Grand Prix,Williams,Ralf Schumacher,Juan Pablo Montoya,28,109,1,2,10.0,8.0,1,1,1
2003,11,British Grand Prix,BAR,Jacques Villeneuve,Jenson Button,32,126,10,8,0.0,1.0,0,,0
2003,11,British Grand Prix,BAR,Jenson Button,Jacques Villeneuve,23,60,8,10,1.0,0.0,1,,1
2003,11,British Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,34,188,4,1,5.0,10.0,0,0,0
2003,11,British Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,31,172,1,4,10.0,5.0,1,1,1
2003,11,British Grand Prix,Jaguar,Antônio Pizzonia,Mark Webber,22,10,,,,,,1,
2003,11,British Grand Prix,Jaguar,Mark Webber,Antônio Pizzonia,26,26,,,,,,0,
2003,11,British Grand Prix,Jordan,Giancarlo Fisichella,Ralph Firman,30,118,,,,,,1,
2003,11,British Grand Prix,Jordan,Ralph Firman,Giancarlo Fisichella,28,10,,,,,,0,
2003,11,British Grand Prix,McLaren,David Coulthard,Kimi Räikkönen,32,151,5,3,4.0,6.0,0,0,0
2003,11,British Grand Prix,McLaren,Kimi Räikkönen,David Coulthard,23,44,3,5,6.0,4.0,1,1,1
2003,11,British Grand Prix,Minardi,Jos Verstappen,Justin Wilson,31,100,15,16,0.0,0.0,1,0,1
2003,11,British Grand Prix,Minardi,Justin Wilson,Jos Verstappen,24,10,16,15,0.0,0.0,0,1,1
2003,11,British Grand Prix,Renault,Fernando Alonso,Jarno Trulli,21,27,,,,,,0,
2003,11,British Grand Prix,Renault,Jarno Trulli,Fernando Alonso,29,105,,,,,,1,
2003,11,British Grand Prix,Sauber,Heinz-Harald Frentzen,Nick Heidfeld,36,149,12,17,0.0,0.0,1,1,1
2003,11,British Grand Prix,Sauber,Nick Heidfeld,Heinz-Harald Frentzen,26,60,17,12,0.0,0.0,0,0,0
2003,11,British Grand Prix,Toyota,Cristiano da Matta,Olivier Panis,29,10,7,11,2.0,0.0,1,1,1
2003,11,British Grand Prix,Toyota,Olivier Panis,Cristiano da Matta,36,134,11,7,0.0,2.0,0,0,0
2003,11,British Grand Prix,Williams,Juan Pablo Montoya,Ralf Schumacher,27,44,2,9,8.0,0.0,1,0,1
2003,11,British Grand Prix,Williams,Ralf Schumacher,Juan Pablo Montoya,28,110,9,2,0.0,8.0,0,1,0
2003,12,German Grand Prix,BAR,Jacques Villeneuve,Jenson Button,32,127,9,8,0.0,1.0,0,1,1
2003,12,German Grand Prix,BAR,Jenson Button,Jacques Villeneuve,23,61,8,9,1.0,0.0,1,0,1
2003,12,German Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,34,189,,,,,,0,
2003,12,German Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,31,173,,,,,,1,
2003,12,German Grand Prix,Jaguar,Justin Wilson,Mark Webber,25,11,,,,,,0,
2003,12,German Grand Prix,Jaguar,Mark Webber,Justin Wilson,26,27,,,,,,1,
2003,12,German Grand Prix,Jordan,Giancarlo Fisichella,Ralph Firman,30,119,,,,,,1,
2003,12,German Grand Prix,Jordan,Ralph Firman,Giancarlo Fisichella,28,11,,,,,,0,
2003,12,German Grand Prix,McLaren,David Coulthard,Kimi Räikkönen,32,152,,,,,,0,
2003,12,German Grand Prix,McLaren,Kimi Räikkönen,David Coulthard,23,45,,,,,,1,
2003,12,German Grand Prix,Minardi,Jos Verstappen,Nicolas Kiesa,31,101,,,,,,1,
2003,12,German Grand Prix,Minardi,Nicolas Kiesa,Jos Verstappen,25,0,,,,,,0,
2003,12,German Grand Prix,Renault,Fernando Alonso,Jarno Trulli,22,28,4,3,5.0,6.0,0,0,1
2003,12,German Grand Prix,Renault,Jarno Trulli,Fernando Alonso,29,106,3,4,6.0,5.0,1,1,1
2003,12,German Grand Prix,Sauber,Heinz-Harald Frentzen,Nick Heidfeld,36,150,,,,,,1,
2003,12,German Grand Prix,Sauber,Nick Heidfeld,Heinz-Harald Frentzen,26,61,,,,,,0,
2003,12,German Grand Prix,Toyota,Cristiano da Matta,Olivier Panis,29,11,6,5,3.0,4.0,0,0,1
2003,12,German Grand Prix,Toyota,Olivier Panis,Cristiano da Matta,36,135,5,6,4.0,3.0,1,1,1
2003,12,German Grand Prix,Williams,Juan Pablo Montoya,Ralf Schumacher,27,45,,,,,,1,
2003,12,German Grand Prix,Williams,Ralf Schumacher,Juan Pablo Montoya,28,111,,,,,,0,
2003,13,Hungarian Grand Prix,BAR,Jacques Villeneuve,Jenson Button,32,128,,,,,,0,
2003,13,Hungarian Grand Prix,BAR,Jenson Button,Jacques Villeneuve,23,62,,,,,,1,
2003,13,Hungarian Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,34,190,,,,,,0,
2003,13,Hungarian Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,31,174,,,,,,1,
2003,13,Hungarian Grand Prix,Jaguar,Justin Wilson,Mark Webber,25,12,,,,,,0,
2003,13,Hungarian Grand Prix,Jaguar,Mark Webber,Justin Wilson,26,28,,,,,,1,
2003,13,Hungarian Grand Prix,Jordan,Giancarlo Fisichella,Zsolt Baumgartner,30,120,,,,,,1,
2003,13,Hungarian Grand Prix,Jordan,Zsolt Baumgartner,Giancarlo Fisichella,22,0,,,,,,0,
2003,13,Hungarian Grand Prix,McLaren,David Coulthard,Kimi Räikkönen,32,153,5,2,4.0,8.0,0,0,0
2003,13,Hungarian Grand Prix,McLaren,Kimi Räikkönen,David Coulthard,23,46,2,5,8.0,4.0,1,1,1
2003,13,Hungarian Grand Prix,Minardi,Jos Verstappen,Nicolas Kiesa,31,102,12,13,0.0,0.0,1,1,1
2003,13,Hungarian Grand Prix,Minardi,Nicolas Kiesa,Jos Verstappen,25,1,13,12,0.0,0.0,0,0,1
2003,13,Hungarian Grand Prix,Renault,Fernando Alonso,Jarno Trulli,22,29,1,7,10.0,2.0,1,1,1
2003,13,Hungarian Grand Prix,Renault,Jarno Trulli,Fernando Alonso,29,107,7,1,2.0,10.0,0,0,0
2003,13,Hungarian Grand Prix,Sauber,Heinz-Harald Frentzen,Nick Heidfeld,36,151,,,,,,0,
2003,13,Hungarian Grand Prix,Sauber,Nick Heidfeld,Heinz-Harald Frentzen,26,62,,,,,,1,
2003,13,Hungarian Grand Prix,Toyota,Cristiano da Matta,Olivier Panis,29,12,,,,,,0,
2003,13,Hungarian Grand Prix,Toyota,Olivier Panis,Cristiano da Matta,36,136,,,,,,1,
2003,13,Hungarian Grand Prix,Williams,Juan Pablo Montoya,Ralf Schumacher,27,46,3,4,6.0,5.0,1,0,1
2003,13,Hungarian Grand Prix,Williams,Ralf Schumacher,Juan Pablo Montoya,28,112,4,3,5.0,6.0,0,1,1
2003,14,Italian Grand Prix,BAR,Jacques Villeneuve,Jenson Button,32,129,,,,,,0,
2003,14,Italian Grand Prix,BAR,Jenson Button,Jacques Villeneuve,23,63,,,,,,1,
2003,14,Italian Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,34,191,1,3,10.0,6.0,1,1,1
2003,14,Italian Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,31,175,3,1,6.0,10.0,0,0,0
2003,14,Italian Grand Prix,Jaguar,Justin Wilson,Mark Webber,25,13,,,,,,0,
2003,14,Italian Grand Prix,Jaguar,Mark Webber,Justin Wilson,27,29,,,,,,1,
2003,14,Italian Grand Prix,Jordan,Giancarlo Fisichella,Zsolt Baumgartner,30,121,10,11,0.0,0.0,1,1,1
2003,14,Italian Grand Prix,Jordan,Zsolt Baumgartner,Giancarlo Fisichella,22,1,11,10,0.0,0.0,0,0,1
2003,14,Italian Grand Prix,McLaren,David Coulthard,Kimi Räikkönen,32,154,,,,,,0,
2003,14,Italian Grand Prix,McLaren,Kimi Räikkönen,David Coulthard,23,47,,,,,,1,
2003,14,Italian Grand Prix,Minardi,Jos Verstappen,Nicolas Kiesa,31,103,,,,,,1,
2003,14,Italian Grand Prix,Minardi,Nicolas Kiesa,Jos Verstappen,25,2,,,,,,0,
2003,14,Italian Grand Prix,Renault,Fernando Alonso,Jarno Trulli,22,30,,,,,,0,
2003,14,Italian Grand Prix,Renault,Jarno Trulli,Fernando Alonso,29,108,,,,,,1,
2003,14,Italian Grand Prix,Sauber,Heinz-Harald Frentzen,Nick Heidfeld,36,152,13,9,0.0,0.0,0,1,0
2003,14,Italian Grand Prix,Sauber,Nick Heidfeld,Heinz-Harald Frentzen,26,63,9,13,0.0,0.0,1,0,1
2003,14,Italian Grand Prix,Toyota,Cristiano da Matta,Olivier Panis,29,13,,,,,,0,
2003,14,Italian Grand Prix,Toyota,Olivier Panis,Cristiano da Matta,37,137,,,,,,1,
2003,14,Italian Grand Prix,Williams,Juan Pablo Montoya,Marc Gené,27,47,2,5,8.0,4.0,1,1,1
2003,14,Italian Grand Prix,Williams,Marc Gené,Juan Pablo Montoya,29,33,5,2,4.0,8.0,0,0,0
2003,15,United States Grand Prix,BAR,Jacques Villeneuve,Jenson Button,32,130,,,,,,0,
2003,15,United States Grand Prix,BAR,Jenson Button,Jacques Villeneuve,23,64,,,,,,1,
2003,15,United States Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,34,192,,,,,,0,
2003,15,United States Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,31,176,,,,,,1,
2003,15,United States Grand Prix,Jaguar,Justin Wilson,Mark Webber,25,14,,,,,,0,
2003,15,United States Grand Prix,Jaguar,Mark Webber,Justin Wilson,27,30,,,,,,1,
2003,15,United States Grand Prix,Jordan,Giancarlo Fisichella,Ralph Firman,30,122,,,,,,1,
2003,15,United States Grand Prix,Jordan,Ralph Firman,Giancarlo Fisichella,28,12,,,,,,0,
2003,15,United States Grand Prix,McLaren,David Coulthard,Kimi Räikkönen,32,155,,,,,,0,
2003,15,United States Grand Prix,McLaren,Kimi Räikkönen,David Coulthard,23,48,,,,,,1,
2003,15,United States Grand Prix,Minardi,Jos Verstappen,Nicolas Kiesa,31,104,10,11,0.0,0.0,1,1,1
2003,15,United States Grand Prix,Minardi,Nicolas Kiesa,Jos Verstappen,25,3,11,10,0.0,0.0,0,0,1
2003,15,United States Grand Prix,Renault,Fernando Alonso,Jarno Trulli,22,31,,,,,,1,
2003,15,United States Grand Prix,Renault,Jarno Trulli,Fernando Alonso,29,109,,,,,,0,
2003,15,United States Grand Prix,Sauber,Heinz-Harald Frentzen,Nick Heidfeld,36,153,3,5,6.0,4.0,1,0,1
2003,15,United States Grand Prix,Sauber,Nick Heidfeld,Heinz-Harald Frentzen,26,64,5,3,4.0,6.0,0,1,0
2003,15,United States Grand Prix,Toyota,Cristiano da Matta,Olivier Panis,30,14,,,,,,0,
2003,15,United States Grand Prix,Toyota,Olivier Panis,Cristiano da Matta,37,138,,,,,,1,
2003,15,United States Grand Prix,Williams,Juan Pablo Montoya,Ralf Schumacher,28,48,,,,,,1,
2003,15,United States Grand Prix,Williams,Ralf Schumacher,Juan Pablo Montoya,28,113,,,,,,0,
2003,16,Japanese Grand Prix,BAR,Jenson Button,Takuma Sato,23,65,4,6,5.0,3.0,1,1,1
2003,16,Japanese Grand Prix,BAR,Takuma Sato,Jenson Button,26,17,6,4,3.0,5.0,0,0,0
2003,16,Japanese Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,34,193,8,1,1.0,10.0,0,0,0
2003,16,Japanese Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,31,177,1,8,10.0,1.0,1,1,1
2003,16,Japanese Grand Prix,Jaguar,Justin Wilson,Mark Webber,25,15,13,11,0.0,0.0,0,0,0
2003,16,Japanese Grand Prix,Jaguar,Mark Webber,Justin Wilson,27,31,11,13,0.0,0.0,1,1,1
2003,16,Japanese Grand Prix,Jordan,Giancarlo Fisichella,Ralph Firman,30,123,,,,,,0,
2003,16,Japanese Grand Prix,Jordan,Ralph Firman,Giancarlo Fisichella,28,13,,,,,,1,
2003,16,Japanese Grand Prix,McLaren,David Coulthard,Kimi Räikkönen,32,156,3,2,6.0,8.0,0,1,1
2003,16,Japanese Grand Prix,McLaren,Kimi Räikkönen,David Coulthard,23,49,2,3,8.0,6.0,1,0,1
2003,16,Japanese Grand Prix,Minardi,Jos Verstappen,Nicolas Kiesa,31,105,15,16,0.0,0.0,1,1,1
2003,16,Japanese Grand Prix,Minardi,Nicolas Kiesa,Jos Verstappen,25,4,16,15,0.0,0.0,0,0,1
2003,16,Japanese Grand Prix,Sauber,Heinz-Harald Frentzen,Nick Heidfeld,36,154,,,,,,0,
2003,16,Japanese Grand Prix,Sauber,Nick Heidfeld,Heinz-Harald Frentzen,26,65,,,,,,1,
2003,16,Japanese Grand Prix,Toyota,Cristiano da Matta,Olivier Panis,30,15,7,10,2.0,0.0,1,1,1
2003,16,Japanese Grand Prix,Toyota,Olivier Panis,Cristiano da Matta,37,139,10,7,0.0,2.0,0,0,0
2004,1,Australian Grand Prix,BAR,Jenson Button,Takuma Sato,24,66,6,9,3.0,0.0,1,1,1
2004,1,Australian Grand Prix,BAR,Takuma Sato,Jenson Button,27,18,9,6,0.0,3.0,0,0,0
2004,1,Australian Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,35,194,1,2,10.0,8.0,1,1,1
2004,1,Australian Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,31,178,2,1,8.0,10.0,0,0,1
2004,1,Australian Grand Prix,Jordan,Giorgio Pantano,Nick Heidfeld,25,0,,,,,,0,
2004,1,Australian Grand Prix,Jordan,Nick Heidfeld,Giorgio Pantano,26,66,,,,,,1,
2004,1,Australian Grand Prix,McLaren,David Coulthard,Kimi Räikkönen,32,157,,,,,,0,
2004,1,Australian Grand Prix,McLaren,Kimi Räikkönen,David Coulthard,24,50,,,,,,1,
2004,1,Australian Grand Prix,Renault,Fernando Alonso,Jarno Trulli,22,33,3,7,6.0,2.0,1,1,1
2004,1,Australian Grand Prix,Renault,Jarno Trulli,Fernando Alonso,29,111,7,3,2.0,6.0,0,0,0
2004,1,Australian Grand Prix,Sauber,Felipe Massa,Giancarlo Fisichella,22,16,,,,,,1,
2004,1,Australian Grand Prix,Sauber,Giancarlo Fisichella,Felipe Massa,31,124,,,,,,0,
2004,1,Australian Grand Prix,Toyota,Cristiano da Matta,Olivier Panis,30,16,12,13,0.0,0.0,1,,1
2004,1,Australian Grand Prix,Toyota,Olivier Panis,Cristiano da Matta,37,140,13,12,0.0,0.0,0,,1
2004,1,Australian Grand Prix,Williams,Juan Pablo Montoya,Ralf Schumacher,28,50,5,4,4.0,5.0,0,1,1
2004,1,Australian Grand Prix,Williams,Ralf Schumacher,Juan Pablo Montoya,28,115,4,5,5.0,4.0,1,0,1
2004,2,Malaysian Grand Prix,BAR,Jenson Button,Takuma Sato,24,67,3,15,6.0,0.0,1,,1
2004,2,Malaysian Grand Prix,BAR,Takuma Sato,Jenson Button,27,19,15,3,0.0,6.0,0,,0
2004,2,Malaysian Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,35,195,1,4,10.0,5.0,1,1,1
2004,2,Malaysian Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,31,179,4,1,5.0,10.0,0,0,0
2004,2,Malaysian Grand Prix,Jaguar,Christian Klien,Mark Webber,21,1,,,,,,0,
2004,2,Malaysian Grand Prix,Jaguar,Mark Webber,Christian Klien,27,33,,,,,,1,
2004,2,Malaysian Grand Prix,Jordan,Giorgio Pantano,Nick Heidfeld,25,1,,,,,,0,
2004,2,Malaysian Grand Prix,Jordan,Nick Heidfeld,Giorgio Pantano,26,67,,,,,,1,
2004,2,Malaysian Grand Prix,McLaren,David Coulthard,Kimi Räikkönen,32,158,,,,,,0,
2004,2,Malaysian Grand Prix,McLaren,Kimi Räikkönen,David Coulthard,24,51,,,,,,1,
2004,2,Malaysian Grand Prix,Minardi,Gianmaria Bruni,Zsolt Baumgartner,22,1,14,16,0.0,0.0,1,1,1
2004,2,Malaysian Grand Prix,Minardi,Zsolt Baumgartner,Gianmaria Bruni,23,3,16,14,0.0,0.0,0,0,0
2004,2,Malaysian Grand Prix,Renault,Fernando Alonso,Jarno Trulli,22,34,7,5,2.0,4.0,0,,0
2004,2,Malaysian Grand Prix,Renault,Jarno Trulli,Fernando Alonso,29,112,5,7,4.0,2.0,1,,1
2004,2,Malaysian Grand Prix,Sauber,Felipe Massa,Giancarlo Fisichella,22,17,8,11,1.0,0.0,1,1,1
2004,2,Malaysian Grand Prix,Sauber,Giancarlo Fisichella,Felipe Massa,31,125,11,8,0.0,1.0,0,0,0
2004,2,Malaysian Grand Prix,Toyota,Cristiano da Matta,Olivier Panis,30,17,9,12,0.0,0.0,1,1,1
2004,2,Malaysian Grand Prix,Toyota,Olivier Panis,Cristiano da Matta,37,141,12,9,0.0,0.0,0,0,0
2004,2,Malaysian Grand Prix,Williams,Juan Pablo Montoya,Ralf Schumacher,28,51,,,,,,1,
2004,2,Malaysian Grand Prix,Williams,Ralf Schumacher,Juan Pablo Montoya,28,116,,,,,,0,
2004,3,Bahrain Grand Prix,BAR,Jenson Button,Takuma Sato,24,68,3,5,6.0,4.0,1,0,1
2004,3,Bahrain Grand Prix,BAR,Takuma Sato,Jenson Button,27,20,5,3,4.0,6.0,0,1,0
2004,3,Bahrain Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,35,196,1,2,10.0,8.0,1,1,1
2004,3,Bahrain Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,31,180,2,1,8.0,10.0,0,0,1
2004,3,Bahrain Grand Prix,Jaguar,Christian Klien,Mark Webber,21,2,14,8,0.0,1.0,0,1,0
2004,3,Bahrain Grand Prix,Jaguar,Mark Webber,Christian Klien,27,34,8,14,1.0,0.0,1,0,1
2004,3,Bahrain Grand Prix,Jordan,Giorgio Pantano,Nick Heidfeld,25,2,16,15,0.0,0.0,0,0,1
2004,3,Bahrain Grand Prix,Jordan,Nick Heidfeld,Giorgio Pantano,26,68,15,16,0.0,0.0,1,1,1
2004,3,Bahrain Grand Prix,Minardi,Gianmaria Bruni,Zsolt Baumgartner,22,2,,,,,,1,
2004,3,Bahrain Grand Prix,Minardi,Zsolt Baumgartner,Gianmaria Bruni,23,4,,,,,,0,
2004,3,Bahrain Grand Prix,Renault,Fernando Alonso,Jarno Trulli,22,35,6,4,3.0,5.0,0,0,0
2004,3,Bahrain Grand Prix,Renault,Jarno Trulli,Fernando Alonso,29,113,4,6,5.0,3.0,1,1,1
2004,3,Bahrain Grand Prix,Sauber,Felipe Massa,Giancarlo Fisichella,22,18,12,11,0.0,0.0,0,0,1
2004,3,Bahrain Grand Prix,Sauber,Giancarlo Fisichella,Felipe Massa,31,126,11,12,0.0,0.0,1,1,1
2004,3,Bahrain Grand Prix,Toyota,Cristiano da Matta,Olivier Panis,30,18,10,9,0.0,0.0,0,0,1
2004,3,Bahrain Grand Prix,Toyota,Olivier Panis,Cristiano da Matta,37,142,9,10,0.0,0.0,1,1,1
2004,3,Bahrain Grand Prix,Williams,Juan Pablo Montoya,Ralf Schumacher,28,52,13,7,0.0,2.0,0,1,0
2004,3,Bahrain Grand Prix,Williams,Ralf Schumacher,Juan Pablo Montoya,28,117,7,13,2.0,0.0,1,0,1
2004,4,San Marino Grand Prix,BAR,Jenson Button,Takuma Sato,24,69,,,,,,1,
2004,4,San Marino Grand Prix,BAR,Takuma Sato,Jenson Button,27,21,,,,,,0,
2004,4,San Marino Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,35,197,1,6,10.0,3.0,1,1,1
2004,4,San Marino Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,31,181,6,1,3.0,10.0,0,0,0
2004,4,San Marino Grand Prix,Jaguar,Christian Klien,Mark Webber,21,3,14,13,0.0,0.0,0,0,1
2004,4,San Marino Grand Prix,Jaguar,Mark Webber,Christian Klien,27,35,13,14,0.0,0.0,1,1,1
2004,4,San Marino Grand Prix,Jordan,Giorgio Pantano,Nick Heidfeld,25,3,,,,,,1,
2004,4,San Marino Grand Prix,Jordan,Nick Heidfeld,Giorgio Pantano,26,69,,,,,,0,
2004,4,San Marino Grand Prix,McLaren,David Coulthard,Kimi Räikkönen,33,160,12,8,0.0,1.0,0,,0
2004,4,San Marino Grand Prix,McLaren,Kimi Räikkönen,David Coulthard,24,53,8,12,1.0,0.0,1,,1
2004,4,San Marino Grand Prix,Minardi,Gianmaria Bruni,Zsolt Baumgartner,22,3,,,,,,1,
2004,4,San Marino Grand Prix,Minardi,Zsolt Baumgartner,Gianmaria Bruni,23,5,,,,,,0,
2004,4,San Marino Grand Prix,Renault,Fernando Alonso,Jarno Trulli,22,36,4,5,5.0,4.0,1,1,1
2004,4,San Marino Grand Prix,Renault,Jarno Trulli,Fernando Alonso,29,114,5,4,4.0,5.0,0,0,1
2004,4,San Marino Grand Prix,Sauber,Felipe Massa,Giancarlo Fisichella,23,19,10,9,0.0,0.0,0,,1
2004,4,San Marino Grand Prix,Sauber,Giancarlo Fisichella,Felipe Massa,31,127,9,10,0.0,0.0,1,,1
2004,4,San Marino Grand Prix,Toyota,Cristiano da Matta,Olivier Panis,30,19,,,,,,1,
2004,4,San Marino Grand Prix,Toyota,Olivier Panis,Cristiano da Matta,37,143,,,,,,0,
2004,4,San Marino Grand Prix,Williams,Juan Pablo Montoya,Ralf Schumacher,28,53,3,7,6.0,2.0,1,1,1
2004,4,San Marino Grand Prix,Williams,Ralf Schumacher,Juan Pablo Montoya,28,118,7,3,2.0,6.0,0,0,0
2004,5,Spanish Grand Prix,BAR,Jenson Button,Takuma Sato,24,70,8,5,1.0,4.0,0,0,0
2004,5,Spanish Grand Prix,BAR,Takuma Sato,Jenson Button,27,22,5,8,4.0,1.0,1,1,1
2004,5,Spanish Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,35,198,1,2,10.0,8.0,1,1,1
2004,5,Spanish Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,31,182,2,1,8.0,10.0,0,0,1
2004,5,Spanish Grand Prix,Jaguar,Christian Klien,Mark Webber,21,4,,,,,,0,
2004,5,Spanish Grand Prix,Jaguar,Mark Webber,Christian Klien,27,36,,,,,,1,
2004,5,Spanish Grand Prix,Jordan,Giorgio Pantano,Nick Heidfeld,25,4,,,,,,0,
2004,5,Spanish Grand Prix,Jordan,Nick Heidfeld,Giorgio Pantano,26,70,,,,,,1,
2004,5,Spanish Grand Prix,McLaren,David Coulthard,Kimi Räikkönen,33,161,10,11,0.0,0.0,1,1,1
2004,5,Spanish Grand Prix,McLaren,Kimi Räikkönen,David Coulthard,24,54,11,10,0.0,0.0,0,0,1
2004,5,Spanish Grand Prix,Minardi,Gianmaria Bruni,Zsolt Baumgartner,22,4,,,,,,1,
2004,5,Spanish Grand Prix,Minardi,Zsolt Baumgartner,Gianmaria Bruni,23,6,,,,,,0,
2004,5,Spanish Grand Prix,Renault,Fernando Alonso,Jarno Trulli,22,37,4,3,5.0,6.0,0,0,1
2004,5,Spanish Grand Prix,Renault,Jarno Trulli,Fernando Alonso,29,115,3,4,6.0,5.0,1,1,1
2004,5,Spanish Grand Prix,Sauber,Felipe Massa,Giancarlo Fisichella,23,20,9,7,0.0,2.0,0,0,0
2004,5,Spanish Grand Prix,Sauber,Giancarlo Fisichella,Felipe Massa,31,128,7,9,2.0,0.0,1,1,1
2004,5,Spanish Grand Prix,Toyota,Cristiano da Matta,Olivier Panis,30,20,,,,,,0,
2004,5,Spanish Grand Prix,Toyota,Olivier Panis,Cristiano da Matta,37,144,,,,,,1,
2004,5,Spanish Grand Prix,Williams,Juan Pablo Montoya,Ralf Schumacher,28,54,,,,,,1,
2004,5,Spanish Grand Prix,Williams,Ralf Schumacher,Juan Pablo Montoya,28,119,,,,,,0,
2004,6,Monaco Grand Prix,BAR,Jenson Button,Takuma Sato,24,71,,,,,,1,
2004,6,Monaco Grand Prix,BAR,Takuma Sato,Jenson Button,27,23,,,,,,0,
2004,6,Monaco Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,35,199,,,,,,1,
2004,6,Monaco Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,32,183,,,,,,0,
2004,6,Monaco Grand Prix,Jaguar,Christian Klien,Mark Webber,21,5,,,,,,0,
2004,6,Monaco Grand Prix,Jaguar,Mark Webber,Christian Klien,27,37,,,,,,1,
2004,6,Monaco Grand Prix,Jordan,Giorgio Pantano,Nick Heidfeld,25,5,,,,,,0,
2004,6,Monaco Grand Prix,Jordan,Nick Heidfeld,Giorgio Pantano,27,71,,,,,,1,
2004,6,Monaco Grand Prix,McLaren,David Coulthard,Kimi Räikkönen,33,162,,,,,,0,
2004,6,Monaco Grand Prix,McLaren,Kimi Räikkönen,David Coulthard,24,55,,,,,,1,
2004,6,Monaco Grand Prix,Minardi,Gianmaria Bruni,Zsolt Baumgartner,22,5,,,,,,0,
2004,6,Monaco Grand Prix,Minardi,Zsolt Baumgartner,Gianmaria Bruni,23,7,,,,,,1,
2004,6,Monaco Grand Prix,Renault,Fernando Alonso,Jarno Trulli,22,38,,,,,,0,
2004,6,Monaco Grand Prix,Renault,Jarno Trulli,Fernando Alonso,29,116,,,,,,1,
2004,6,Monaco Grand Prix,Sauber,Felipe Massa,Giancarlo Fisichella,23,21,,,,,,0,
2004,6,Monaco Grand Prix,Sauber,Giancarlo Fisichella,Felipe Massa,31,129,,,,,,1,
2004,6,Monaco Grand Prix,Toyota,Cristiano da Matta,Olivier Panis,30,21,6,8,3.0,1.0,1,0,1
2004,6,Monaco Grand Prix,Toyota,Olivier Panis,Cristiano da Matta,37,145,8,6,1.0,3.0,0,1,0
2004,6,Monaco Grand Prix,Williams,Juan Pablo Montoya,Ralf Schumacher,28,55,,,,,,0,
2004,6,Monaco Grand Prix,Williams,Ralf Schumacher,Juan Pablo Montoya,28,120,,,,,,1,
2004,7,European Grand Prix,BAR,Jenson Button,Takuma Sato,24,72,,,,,,0,
2004,7,European Grand Prix,BAR,Takuma Sato,Jenson Button,27,24,,,,,,1,
2004,7,European Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,35,200,1,2,10.0,8.0,1,1,1
2004,7,European Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,32,184,2,1,8.0,10.0,0,0,1
2004,7,European Grand Prix,Jaguar,Christian Klien,Mark Webber,21,6,12,7,0.0,2.0,0,1,0
2004,7,European Grand Prix,Jaguar,Mark Webber,Christian Klien,27,38,7,12,2.0,0.0,1,0,1
2004,7,European Grand Prix,Jordan,Giorgio Pantano,Nick Heidfeld,25,6,13,10,0.0,0.0,0,0,0
2004,7,European Grand Prix,Jordan,Nick Heidfeld,Giorgio Pantano,27,72,10,13,0.0,0.0,1,1,1
2004,7,European Grand Prix,Minardi,Gianmaria Bruni,Zsolt Baumgartner,23,6,14,15,0.0,0.0,1,,1
2004,7,European Grand Prix,Minardi,Zsolt Baumgartner,Gianmaria Bruni,23,8,15,14,0.0,0.0,0,,1
2004,7,European Grand Prix,Renault,Fernando Alonso,Jarno Trulli,22,39,5,4,4.0,5.0,0,0,1
2004,7,European Grand Prix,Renault,Jarno Trulli,Fernando Alonso,29,117,4,5,5.0,4.0,1,1,1
2004,7,European Grand Prix,Sauber,Felipe Massa,Giancarlo Fisichella,23,22,9,6,0.0,3.0,0,,0
2004,7,European Grand Prix,Sauber,Giancarlo Fisichella,Felipe Massa,31,130,6,9,3.0,0.0,1,,1
2004,7,European Grand Prix,Toyota,Cristiano da Matta,Olivier Panis,30,22,,,,,,0,
2004,7,European Grand Prix,Toyota,Olivier Panis,Cristiano da Matta,37,146,,,,,,1,
2004,7,European Grand Prix,Williams,Juan Pablo Montoya,Ralf Schumacher,28,56,,,,,,1,
2004,7,European Grand Prix,Williams,Ralf Schumacher,Juan Pablo Montoya,28,121,,,,,,0,
2004,8,Canadian Grand Prix,BAR,Jenson Button,Takuma Sato,24,73,,,,,,1,
2004,8,Canadian Grand Prix,BAR,Takuma Sato,Jenson Button,27,25,,,,,,0,
2004,8,Canadian Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,35,201,1,2,10.0,8.0,1,1,1
2004,8,Canadian Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,32,185,2,1,8.0,10.0,0,0,1
2004,8,Canadian Grand Prix,Jaguar,Christian Klien,Mark Webber,21,7,,,,,,1,
2004,8,Canadian Grand Prix,Jaguar,Mark Webber,Christian Klien,27,39,,,,,,0,
2004,8,Canadian Grand Prix,Jordan,Nick Heidfeld,Timo Glock,27,73,8,7,1.0,2.0,0,1,1
2004,8,Canadian Grand Prix,Jordan,Timo Glock,Nick Heidfeld,22,0,7,8,2.0,1.0,1,0,1
2004,8,Canadian Grand Prix,McLaren,David Coulthard,Kimi Räikkönen,33,164,6,5,3.0,4.0,0,0,1
2004,8,Canadian Grand Prix,McLaren,Kimi Räikkönen,David Coulthard,24,57,5,6,4.0,3.0,1,1,1
2004,8,Canadian Grand Prix,Renault,Fernando Alonso,Jarno Trulli,22,40,,,,,,0,
2004,8,Canadian Grand Prix,Renault,Jarno Trulli,Fernando Alonso,29,118,,,,,,1,
2004,8,Canadian Grand Prix,Toyota,Cristiano da Matta,Olivier Panis,30,23,,,,,,1,
2004,8,Canadian Grand Prix,Toyota,Olivier Panis,Cristiano da Matta,37,147,,,,,,0,
2004,8,Canadian Grand Prix,Williams,Juan Pablo Montoya,Ralf Schumacher,28,57,,,,,,0,
2004,8,Canadian Grand Prix,Williams,Ralf Schumacher,Juan Pablo Montoya,28,122,,,,,,1,
2004,9,United States Grand Prix,BAR,Jenson Button,Takuma Sato,24,74,,,,,,0,
2004,9,United States Grand Prix,BAR,Takuma Sato,Jenson Button,27,26,,,,,,1,
2004,9,United States Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,35,202,1,2,10.0,8.0,1,0,1
2004,9,United States Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,32,186,2,1,8.0,10.0,0,1,1
2004,9,United States Grand Prix,Jaguar,Christian Klien,Mark Webber,21,8,,,,,,0,
2004,9,United States Grand Prix,Jaguar,Mark Webber,Christian Klien,27,40,,,,,,1,
2004,9,United States Grand Prix,Jordan,Giorgio Pantano,Nick Heidfeld,25,7,,,,,,0,
2004,9,United States Grand Prix,Jordan,Nick Heidfeld,Giorgio Pantano,27,74,,,,,,1,
2004,9,United States Grand Prix,McLaren,David Coulthard,Kimi Räikkönen,33,165,7,6,2.0,3.0,0,0,1
2004,9,United States Grand Prix,McLaren,Kimi Räikkönen,David Coulthard,24,58,6,7,3.0,2.0,1,1,1
2004,9,United States Grand Prix,Minardi,Gianmaria Bruni,Zsolt Baumgartner,23,8,,,,,,1,
2004,9,United States Grand Prix,Minardi,Zsolt Baumgartner,Gianmaria Bruni,23,10,,,,,,0,
2004,9,United States Grand Prix,Sauber,Felipe Massa,Giancarlo Fisichella,23,24,,,,,,0,
2004,9,United States Grand Prix,Sauber,Giancarlo Fisichella,Felipe Massa,31,132,,,,,,1,
2004,9,United States Grand Prix,Toyota,Cristiano da Matta,Olivier Panis,30,24,,,,,,0,
2004,9,United States Grand Prix,Toyota,Olivier Panis,Cristiano da Matta,37,148,,,,,,1,
2004,9,United States Grand Prix,Williams,Juan Pablo Montoya,Ralf Schumacher,28,58,,,,,,1,
2004,9,United States Grand Prix,Williams,Ralf Schumacher,Juan Pablo Montoya,28,123,,,,,,0,
2004,10,French Grand Prix,BAR,Jenson Button,Takuma Sato,24,75,,,,,,1,
2004,10,French Grand Prix,BAR,Takuma Sato,Jenson Button,27,27,,,,,,0,
2004,10,French Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,35,203,1,3,10.0,6.0,1,1,1
2004,10,French Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,32,187,3,1,6.0,10.0,0,0,0
2004,10,French Grand Prix,Jaguar,Christian Klien,Mark Webber,21,9,11,9,0.0,0.0,0,0,0
2004,10,French Grand Prix,Jaguar,Mark Webber,Christian Klien,27,41,9,11,0.0,0.0,1,1,1
2004,10,French Grand Prix,Jordan,Giorgio Pantano,Nick Heidfeld,25,8,17,16,0.0,0.0,0,0,1
2004,10,French Grand Prix,Jordan,Nick Heidfeld,Giorgio Pantano,27,75,16,17,0.0,0.0,1,1,1
2004,10,French Grand Prix,McLaren,David Coulthard,Kimi Räikkönen,33,166,6,7,3.0,2.0,1,1,1
2004,10,French Grand Prix,McLaren,Kimi Räikkönen,David Coulthard,24,59,7,6,2.0,3.0,0,0,1
2004,10,French Grand Prix,Minardi,Gianmaria Bruni,Zsolt Baumgartner,23,9,,,,,,1,
2004,10,French Grand Prix,Minardi,Zsolt Baumgartner,Gianmaria Bruni,23,11,,,,,,0,
2004,10,French Grand Prix,Renault,Fernando Alonso,Jarno Trulli,22,42,2,4,8.0,5.0,1,1,1
2004,10,French Grand Prix,Renault,Jarno Trulli,Fernando Alonso,29,120,4,2,5.0,8.0,0,0,0
2004,10,French Grand Prix,Sauber,Felipe Massa,Giancarlo Fisichella,23,25,13,12,0.0,0.0,0,0,1
2004,10,French Grand Prix,Sauber,Giancarlo Fisichella,Felipe Massa,31,133,12,13,0.0,0.0,1,1,1
2004,10,French Grand Prix,Toyota,Cristiano da Matta,Olivier Panis,30,25,14,15,0.0,0.0,1,1,1
2004,10,French Grand Prix,Toyota,Olivier Panis,Cristiano da Matta,37,149,15,14,0.0,0.0,0,0,1
2004,10,French Grand Prix,Williams,Juan Pablo Montoya,Marc Gené,28,59,8,10,1.0,0.0,1,1,1
2004,10,French Grand Prix,Williams,Marc Gené,Juan Pablo Montoya,30,34,10,8,0.0,1.0,0,0,0
2004,11,British Grand Prix,BAR,Jenson Button,Takuma Sato,24,76,4,11,5.0,0.0,1,1,1
2004,11,British Grand Prix,BAR,Takuma Sato,Jenson Button,27,28,11,4,0.0,5.0,0,0,0
2004,11,British Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,35,204,1,3,10.0,6.0,1,0,1
2004,11,British Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,32,188,3,1,6.0,10.0,0,1,0
2004,11,British Grand Prix,Jaguar,Christian Klien,Mark Webber,21,10,14,8,0.0,1.0,0,0,0
2004,11,British Grand Prix,Jaguar,Mark Webber,Christian Klien,27,42,8,14,1.0,0.0,1,1,1
2004,11,British Grand Prix,Jordan,Giorgio Pantano,Nick Heidfeld,25,9,,,,,,1,
2004,11,British Grand Prix,Jordan,Nick Heidfeld,Giorgio Pantano,27,76,,,,,,0,
2004,11,British Grand Prix,McLaren,David Coulthard,Kimi Räikkönen,33,167,7,2,2.0,8.0,0,0,0
2004,11,British Grand Prix,McLaren,Kimi Räikkönen,David Coulthard,24,60,2,7,8.0,2.0,1,1,1
2004,11,British Grand Prix,Minardi,Gianmaria Bruni,Zsolt Baumgartner,23,10,,,,,,1,
2004,11,British Grand Prix,Minardi,Zsolt Baumgartner,Gianmaria Bruni,23,12,,,,,,0,
2004,11,British Grand Prix,Renault,Fernando Alonso,Jarno Trulli,22,43,,,,,,0,
2004,11,British Grand Prix,Renault,Jarno Trulli,Fernando Alonso,29,121,,,,,,1,
2004,11,British Grand Prix,Sauber,Felipe Massa,Giancarlo Fisichella,23,26,9,6,0.0,3.0,0,,0
2004,11,British Grand Prix,Sauber,Giancarlo Fisichella,Felipe Massa,31,134,6,9,3.0,0.0,1,,1
2004,11,British Grand Prix,Toyota,Cristiano da Matta,Olivier Panis,30,26,,,,,,0,
2004,11,British Grand Prix,Toyota,Olivier Panis,Cristiano da Matta,37,150,,,,,,1,
2004,11,British Grand Prix,Williams,Juan Pablo Montoya,Marc Gené,28,60,5,12,4.0,0.0,1,1,1
2004,11,British Grand Prix,Williams,Marc Gené,Juan Pablo Montoya,30,35,12,5,0.0,4.0,0,0,0
2004,12,German Grand Prix,BAR,Jenson Button,Takuma Sato,24,77,2,8,8.0,1.0,1,1,1
2004,12,German Grand Prix,BAR,Takuma Sato,Jenson Button,27,29,8,2,1.0,8.0,0,0,0
2004,12,German Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,35,205,1,12,10.0,0.0,1,1,1
2004,12,German Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,32,189,12,1,0.0,10.0,0,0,0
2004,12,German Grand Prix,Jaguar,Christian Klien,Mark Webber,21,11,10,6,0.0,3.0,0,0,0
2004,12,German Grand Prix,Jaguar,Mark Webber,Christian Klien,27,43,6,10,3.0,0.0,1,1,1
2004,12,German Grand Prix,Jordan,Giorgio Pantano,Nick Heidfeld,25,10,,,,,,1,
2004,12,German Grand Prix,Jordan,Nick Heidfeld,Giorgio Pantano,27,77,,,,,,0,
2004,12,German Grand Prix,McLaren,David Coulthard,Kimi Räikkönen,33,168,,,,,,0,
2004,12,German Grand Prix,McLaren,Kimi Räikkönen,David Coulthard,24,61,,,,,,1,
2004,12,German Grand Prix,Minardi,Gianmaria Bruni,Zsolt Baumgartner,23,11,17,16,0.0,0.0,0,1,1
2004,12,German Grand Prix,Minardi,Zsolt Baumgartner,Gianmaria Bruni,23,13,16,17,0.0,0.0,1,0,1
2004,12,German Grand Prix,Renault,Fernando Alonso,Jarno Trulli,22,44,3,11,6.0,0.0,1,1,1
2004,12,German Grand Prix,Renault,Jarno Trulli,Fernando Alonso,30,122,11,3,0.0,6.0,0,0,0
2004,12,German Grand Prix,Sauber,Felipe Massa,Giancarlo Fisichella,23,27,13,9,0.0,0.0,0,0,0
2004,12,German Grand Prix,Sauber,Giancarlo Fisichella,Felipe Massa,31,135,9,13,0.0,0.0,1,1,1
2004,12,German Grand Prix,Toyota,Cristiano da Matta,Olivier Panis,30,27,,,,,,0,
2004,12,German Grand Prix,Toyota,Olivier Panis,Cristiano da Matta,37,151,,,,,,1,
2004,12,German Grand Prix,Williams,Antônio Pizzonia,Juan Pablo Montoya,23,11,7,5,2.0,4.0,0,0,0
2004,12,German Grand Prix,Williams,Juan Pablo Montoya,Antônio Pizzonia,28,61,5,7,4.0,2.0,1,1,1
2004,13,Hungarian Grand Prix,BAR,Jenson Button,Takuma Sato,24,78,5,6,4.0,3.0,1,0,1
2004,13,Hungarian Grand Prix,BAR,Takuma Sato,Jenson Button,27,30,6,5,3.0,4.0,0,1,1
2004,13,Hungarian Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,35,206,1,2,10.0,8.0,1,1,1
2004,13,Hungarian Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,32,190,2,1,8.0,10.0,0,0,1
2004,13,Hungarian Grand Prix,Jaguar,Christian Klien,Mark Webber,21,12,13,10,0.0,0.0,0,0,0
2004,13,Hungarian Grand Prix,Jaguar,Mark Webber,Christian Klien,27,44,10,13,0.0,0.0,1,1,1
2004,13,Hungarian Grand Prix,Jordan,Giorgio Pantano,Nick Heidfeld,25,11,,,,,,0,
2004,13,Hungarian Grand Prix,Jordan,Nick Heidfeld,Giorgio Pantano,27,78,,,,,,1,
2004,13,Hungarian Grand Prix,McLaren,David Coulthard,Kimi Räikkönen,33,169,,,,,,0,
2004,13,Hungarian Grand Prix,McLaren,Kimi Räikkönen,David Coulthard,24,62,,,,,,1,
2004,13,Hungarian Grand Prix,Minardi,Gianmaria Bruni,Zsolt Baumgartner,23,12,14,15,0.0,0.0,1,0,1
2004,13,Hungarian Grand Prix,Minardi,Zsolt Baumgartner,Gianmaria Bruni,23,14,15,14,0.0,0.0,0,1,1
2004,13,Hungarian Grand Prix,Renault,Fernando Alonso,Jarno Trulli,23,45,,,,,,1,
2004,13,Hungarian Grand Prix,Renault,Jarno Trulli,Fernando Alonso,30,123,,,,,,0,
2004,13,Hungarian Grand Prix,Toyota,Olivier Panis,Ricardo Zonta,37,152,,,,,,1,
2004,13,Hungarian Grand Prix,Toyota,Ricardo Zonta,Olivier Panis,28,31,,,,,,0,
2004,13,Hungarian Grand Prix,Williams,Antônio Pizzonia,Juan Pablo Montoya,23,12,7,4,2.0,5.0,0,1,0
2004,13,Hungarian Grand Prix,Williams,Juan Pablo Montoya,Antônio Pizzonia,28,62,4,7,5.0,2.0,1,0,1
2004,14,Belgian Grand Prix,BAR,Jenson Button,Takuma Sato,24,79,,,,,,1,
2004,14,Belgian Grand Prix,BAR,Takuma Sato,Jenson Button,27,31,,,,,,0,
2004,14,Belgian Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,35,207,2,3,8.0,6.0,1,1,1
2004,14,Belgian Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,32,191,3,2,6.0,8.0,0,0,1
2004,14,Belgian Grand Prix,Jaguar,Christian Klien,Mark Webber,21,13,,,,,,0,
2004,14,Belgian Grand Prix,Jaguar,Mark Webber,Christian Klien,28,45,,,,,,1,
2004,14,Belgian Grand Prix,Jordan,Giorgio Pantano,Nick Heidfeld,25,12,,,,,,0,
2004,14,Belgian Grand Prix,Jordan,Nick Heidfeld,Giorgio Pantano,27,79,,,,,,1,
2004,14,Belgian Grand Prix,McLaren,David Coulthard,Kimi Räikkönen,33,170,7,1,2.0,10.0,0,1,0
2004,14,Belgian Grand Prix,McLaren,Kimi Räikkönen,David Coulthard,24,63,1,7,10.0,2.0,1,0,1
2004,14,Belgian Grand Prix,Minardi,Gianmaria Bruni,Zsolt Baumgartner,23,13,,,,,,1,
2004,14,Belgian Grand Prix,Minardi,Zsolt Baumgartner,Gianmaria Bruni,23,15,,,,,,0,
2004,14,Belgian Grand Prix,Renault,Fernando Alonso,Jarno Trulli,23,46,,,,,,0,
2004,14,Belgian Grand Prix,Renault,Jarno Trulli,Fernando Alonso,30,124,,,,,,1,
2004,14,Belgian Grand Prix,Sauber,Felipe Massa,Giancarlo Fisichella,23,29,4,5,5.0,4.0,1,0,1
2004,14,Belgian Grand Prix,Sauber,Giancarlo Fisichella,Felipe Massa,31,137,5,4,4.0,5.0,0,1,1
2004,14,Belgian Grand Prix,Toyota,Olivier Panis,Ricardo Zonta,37,153,,,,,,1,
2004,14,Belgian Grand Prix,Toyota,Ricardo Zonta,Olivier Panis,28,32,,,,,,0,
2004,14,Belgian Grand Prix,Williams,Antônio Pizzonia,Juan Pablo Montoya,23,13,,,,,,0,
2004,14,Belgian Grand Prix,Williams,Juan Pablo Montoya,Antônio Pizzonia,28,63,,,,,,1,
2004,15,Italian Grand Prix,BAR,Jenson Button,Takuma Sato,24,80,3,4,6.0,5.0,1,0,1
2004,15,Italian Grand Prix,BAR,Takuma Sato,Jenson Button,27,32,4,3,5.0,6.0,0,1,1
2004,15,Italian Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,35,208,2,1,8.0,10.0,0,0,1
2004,15,Italian Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,32,192,1,2,10.0,8.0,1,1,1
2004,15,Italian Grand Prix,Jaguar,Christian Klien,Mark Webber,21,14,13,9,0.0,0.0,0,0,0
2004,15,Italian Grand Prix,Jaguar,Mark Webber,Christian Klien,28,46,9,13,0.0,0.0,1,1,1
2004,15,Italian Grand Prix,Jordan,Giorgio Pantano,Nick Heidfeld,25,13,,,,,,0,
2004,15,Italian Grand Prix,Jordan,Nick Heidfeld,Giorgio Pantano,27,80,,,,,,1,
2004,15,Italian Grand Prix,McLaren,David Coulthard,Kimi Räikkönen,33,171,,,,,,0,
2004,15,Italian Grand Prix,McLaren,Kimi Räikkönen,David Coulthard,24,64,,,,,,1,
2004,15,Italian Grand Prix,Minardi,Gianmaria Bruni,Zsolt Baumgartner,23,14,,,,,,0,
2004,15,Italian Grand Prix,Minardi,Zsolt Baumgartner,Gianmaria Bruni,23,16,,,,,,1,
2004,15,Italian Grand Prix,Renault,Fernando Alonso,Jarno Trulli,23,47,,,,,,1,
2004,15,Italian Grand Prix,Renault,Jarno Trulli,Fernando Alonso,30,125,,,,,,0,
2004,15,Italian Grand Prix,Sauber,Felipe Massa,Giancarlo Fisichella,23,30,12,8,0.0,1.0,0,0,0
2004,15,Italian Grand Prix,Sauber,Giancarlo Fisichella,Felipe Massa,31,138,8,12,1.0,0.0,1,1,1
2004,15,Italian Grand Prix,Toyota,Olivier Panis,Ricardo Zonta,38,154,,,,,,0,
2004,15,Italian Grand Prix,Toyota,Ricardo Zonta,Olivier Panis,28,33,,,,,,1,
2004,15,Italian Grand Prix,Williams,Antônio Pizzonia,Juan Pablo Montoya,24,14,7,5,2.0,4.0,0,0,0
2004,15,Italian Grand Prix,Williams,Juan Pablo Montoya,Antônio Pizzonia,28,64,5,7,4.0,2.0,1,1,1
2004,16,Chinese Grand Prix,BAR,Jenson Button,Takuma Sato,24,81,2,6,8.0,3.0,1,1,1
2004,16,Chinese Grand Prix,BAR,Takuma Sato,Jenson Button,27,33,6,2,3.0,8.0,0,0,0
2004,16,Chinese Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,35,209,12,1,0.0,10.0,0,,0
2004,16,Chinese Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,32,193,1,12,10.0,0.0,1,,1
2004,16,Chinese Grand Prix,Jaguar,Christian Klien,Mark Webber,21,15,,,,,,0,
2004,16,Chinese Grand Prix,Jaguar,Mark Webber,Christian Klien,28,47,,,,,,1,
2004,16,Chinese Grand Prix,Jordan,Nick Heidfeld,Timo Glock,27,81,13,15,0.0,0.0,1,1,1
2004,16,Chinese Grand Prix,Jordan,Timo Glock,Nick Heidfeld,22,1,15,13,0.0,0.0,0,0,0
2004,16,Chinese Grand Prix,McLaren,David Coulthard,Kimi Räikkönen,33,172,9,3,0.0,6.0,0,0,0
2004,16,Chinese Grand Prix,McLaren,Kimi Räikkönen,David Coulthard,24,65,3,9,6.0,0.0,1,1,1
2004,16,Chinese Grand Prix,Renault,Fernando Alonso,Jacques Villeneuve,23,48,4,11,5.0,0.0,1,1,1
2004,16,Chinese Grand Prix,Renault,Jacques Villeneuve,Fernando Alonso,33,131,11,4,0.0,5.0,0,0,0
2004,16,Chinese Grand Prix,Sauber,Felipe Massa,Giancarlo Fisichella,23,31,8,7,1.0,2.0,0,1,1
2004,16,Chinese Grand Prix,Sauber,Giancarlo Fisichella,Felipe Massa,31,139,7,8,2.0,1.0,1,0,1
2004,16,Chinese Grand Prix,Toyota,Olivier Panis,Ricardo Zonta,38,155,,,,,,1,
2004,16,Chinese Grand Prix,Toyota,Ricardo Zonta,Olivier Panis,28,34,,,,,,0,
2004,16,Chinese Grand Prix,Williams,Juan Pablo Montoya,Ralf Schumacher,29,65,,,,,,0,
2004,16,Chinese Grand Prix,Williams,Ralf Schumacher,Juan Pablo Montoya,29,124,,,,,,1,
2004,17,Japanese Grand Prix,BAR,Jenson Button,Takuma Sato,24,82,3,4,6.0,5.0,1,0,1
2004,17,Japanese Grand Prix,BAR,Takuma Sato,Jenson Button,27,34,4,3,5.0,6.0,0,1,1
2004,17,Japanese Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,35,210,,,,,,1,
2004,17,Japanese Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,32,194,,,,,,0,
2004,17,Japanese Grand Prix,Jaguar,Christian Klien,Mark Webber,21,16,,,,,,0,
2004,17,Japanese Grand Prix,Jaguar,Mark Webber,Christian Klien,28,48,,,,,,1,
2004,17,Japanese Grand Prix,Jordan,Nick Heidfeld,Timo Glock,27,82,13,15,0.0,0.0,1,1,1
2004,17,Japanese Grand Prix,Jordan,Timo Glock,Nick Heidfeld,22,2,15,13,0.0,0.0,0,0,0
2004,17,Japanese Grand Prix,McLaren,David Coulthard,Kimi Räikkönen,33,173,,,,,,1,
2004,17,Japanese Grand Prix,McLaren,Kimi Räikkönen,David Coulthard,24,66,,,,,,0,
2004,17,Japanese Grand Prix,Renault,Fernando Alonso,Jacques Villeneuve,23,49,5,10,4.0,0.0,1,0,1
2004,17,Japanese Grand Prix,Renault,Jacques Villeneuve,Fernando Alonso,33,132,10,5,0.0,4.0,0,1,0
2004,17,Japanese Grand Prix,Sauber,Felipe Massa,Giancarlo Fisichella,23,32,9,8,0.0,1.0,0,,1
2004,17,Japanese Grand Prix,Sauber,Giancarlo Fisichella,Felipe Massa,31,140,8,9,1.0,0.0,1,,1
2004,17,Japanese Grand Prix,Toyota,Jarno Trulli,Olivier Panis,30,126,11,14,0.0,0.0,1,1,1
2004,17,Japanese Grand Prix,Toyota,Olivier Panis,Jarno Trulli,38,156,14,11,0.0,0.0,0,0,0
2004,17,Japanese Grand Prix,Williams,Juan Pablo Montoya,Ralf Schumacher,29,66,7,2,2.0,8.0,0,0,0
2004,17,Japanese Grand Prix,Williams,Ralf Schumacher,Juan Pablo Montoya,29,125,2,7,8.0,2.0,1,1,1
2004,18,Brazilian Grand Prix,BAR,Jenson Button,Takuma Sato,24,83,,,,,,1,
2004,18,Brazilian Grand Prix,BAR,Takuma Sato,Jenson Button,27,35,,,,,,0,
2004,18,Brazilian Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,35,211,7,3,2.0,6.0,0,0,0
2004,18,Brazilian Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,32,195,3,7,6.0,2.0,1,1,1
2004,18,Brazilian Grand Prix,Jaguar,Christian Klien,Mark Webber,21,17,,,,,,0,
2004,18,Brazilian Grand Prix,Jaguar,Mark Webber,Christian Klien,28,49,,,,,,1,
2004,18,Brazilian Grand Prix,Jordan,Nick Heidfeld,Timo Glock,27,83,,,,,,1,
2004,18,Brazilian Grand Prix,Jordan,Timo Glock,Nick Heidfeld,22,3,,,,,,0,
2004,18,Brazilian Grand Prix,McLaren,David Coulthard,Kimi Räikkönen,33,174,11,2,0.0,8.0,0,0,0
2004,18,Brazilian Grand Prix,McLaren,Kimi Räikkönen,David Coulthard,25,67,2,11,8.0,0.0,1,1,1
2004,18,Brazilian Grand Prix,Minardi,Gianmaria Bruni,Zsolt Baumgartner,23,17,17,16,0.0,0.0,0,,1
2004,18,Brazilian Grand Prix,Minardi,Zsolt Baumgartner,Gianmaria Bruni,23,19,16,17,0.0,0.0,1,,1
2004,18,Brazilian Grand Prix,Renault,Fernando Alonso,Jacques Villeneuve,23,50,4,10,5.0,0.0,1,1,1
2004,18,Brazilian Grand Prix,Renault,Jacques Villeneuve,Fernando Alonso,33,133,10,4,0.0,5.0,0,0,0
2004,18,Brazilian Grand Prix,Sauber,Felipe Massa,Giancarlo Fisichella,23,33,8,9,1.0,0.0,1,1,1
2004,18,Brazilian Grand Prix,Sauber,Giancarlo Fisichella,Felipe Massa,31,141,9,8,0.0,1.0,0,0,1
2004,18,Brazilian Grand Prix,Toyota,Jarno Trulli,Ricardo Zonta,30,127,12,13,0.0,0.0,1,1,1
2004,18,Brazilian Grand Prix,Toyota,Ricardo Zonta,Jarno Trulli,28,35,13,12,0.0,0.0,0,0,1
2004,18,Brazilian Grand Prix,Williams,Juan Pablo Montoya,Ralf Schumacher,29,67,1,5,10.0,4.0,1,1,1
2004,18,Brazilian Grand Prix,Williams,Ralf Schumacher,Juan Pablo Montoya,29,126,5,1,4.0,10.0,0,0,0
2005,1,Australian Grand Prix,BAR,Jenson Button,Takuma Sato,25,84,11,14,0.0,0.0,1,,1
2005,1,Australian Grand Prix,BAR,Takuma Sato,Jenson Button,28,36,14,11,0.0,0.0,0,,0
2005,1,Australian Grand Prix,Jordan,Narain Karthikeyan,Tiago Monteiro,28,0,15,16,0.0,0.0,1,1,1
2005,1,Australian Grand Prix,Jordan,Tiago Monteiro,Narain Karthikeyan,28,0,16,15,0.0,0.0,0,0,1
2005,1,Australian Grand Prix,McLaren,Juan Pablo Montoya,Kimi Räikkönen,29,68,6,8,3.0,1.0,1,1,1
2005,1,Australian Grand Prix,McLaren,Kimi Räikkönen,Juan Pablo Montoya,25,68,8,6,1.0,3.0,0,0,0
2005,1,Australian Grand Prix,Red Bull,Christian Klien,David Coulthard,22,18,7,4,2.0,5.0,0,0,0
2005,1,Australian Grand Prix,Red Bull,David Coulthard,Christian Klien,33,175,4,7,5.0,2.0,1,1,1
2005,1,Australian Grand Prix,Renault,Fernando Alonso,Giancarlo Fisichella,23,51,3,1,6.0,10.0,0,0,0
2005,1,Australian Grand Prix,Renault,Giancarlo Fisichella,Fernando Alonso,32,142,1,3,10.0,6.0,1,1,1
2005,1,Australian Grand Prix,Sauber,Felipe Massa,Jacques Villeneuve,23,34,10,13,0.0,0.0,1,,1
2005,1,Australian Grand Prix,Sauber,Jacques Villeneuve,Felipe Massa,33,134,13,10,0.0,0.0,0,,0
2005,1,Australian Grand Prix,Toyota,Jarno Trulli,Ralf Schumacher,30,128,9,12,0.0,0.0,1,1,1
2005,1,Australian Grand Prix,Toyota,Ralf Schumacher,Jarno Trulli,29,127,12,9,0.0,0.0,0,0,0
2005,1,Australian Grand Prix,Williams,Mark Webber,Nick Heidfeld,28,50,,,,,,1,
2005,1,Australian Grand Prix,Williams,Nick Heidfeld,Mark Webber,27,84,,,,,,0,
2005,2,Malaysian Grand Prix,BAR,Anthony Davidson,Jenson Button,25,2,,,,,,0,
2005,2,Malaysian Grand Prix,BAR,Jenson Button,Anthony Davidson,25,85,,,,,,1,
2005,2,Malaysian Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,36,213,,,,,,0,
2005,2,Malaysian Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,32,197,,,,,,1,
2005,2,Malaysian Grand Prix,Jordan,Narain Karthikeyan,Tiago Monteiro,28,1,11,12,0.0,0.0,1,1,1
2005,2,Malaysian Grand Prix,Jordan,Tiago Monteiro,Narain Karthikeyan,28,1,12,11,0.0,0.0,0,0,1
2005,2,Malaysian Grand Prix,McLaren,Juan Pablo Montoya,Kimi Räikkönen,29,69,4,9,5.0,0.0,1,0,1
2005,2,Malaysian Grand Prix,McLaren,Kimi Räikkönen,Juan Pablo Montoya,25,69,9,4,0.0,5.0,0,1,0
2005,2,Malaysian Grand Prix,Minardi,Christijan Albers,Patrick Friesacher,25,1,,,,,,0,
2005,2,Malaysian Grand Prix,Minardi,Patrick Friesacher,Christijan Albers,24,1,,,,,,1,
2005,2,Malaysian Grand Prix,Red Bull,Christian Klien,David Coulthard,22,19,8,6,1.0,3.0,0,1,0
2005,2,Malaysian Grand Prix,Red Bull,David Coulthard,Christian Klien,33,176,6,8,3.0,1.0,1,0,1
2005,2,Malaysian Grand Prix,Renault,Fernando Alonso,Giancarlo Fisichella,23,52,,,,,,1,
2005,2,Malaysian Grand Prix,Renault,Giancarlo Fisichella,Fernando Alonso,32,143,,,,,,0,
2005,2,Malaysian Grand Prix,Sauber,Felipe Massa,Jacques Villeneuve,23,35,,,,,,1,
2005,2,Malaysian Grand Prix,Sauber,Jacques Villeneuve,Felipe Massa,33,135,,,,,,0,
2005,2,Malaysian Grand Prix,Toyota,Jarno Trulli,Ralf Schumacher,30,129,2,5,8.0,4.0,1,1,1
2005,2,Malaysian Grand Prix,Toyota,Ralf Schumacher,Jarno Trulli,29,128,5,2,4.0,8.0,0,0,0
2005,2,Malaysian Grand Prix,Williams,Mark Webber,Nick Heidfeld,28,51,,,,,,1,
2005,2,Malaysian Grand Prix,Williams,Nick Heidfeld,Mark Webber,27,85,,,,,,0,
2005,3,Bahrain Grand Prix,BAR,Jenson Button,Takuma Sato,25,86,,,,,,1,
2005,3,Bahrain Grand Prix,BAR,Takuma Sato,Jenson Button,28,37,,,,,,0,
2005,3,Bahrain Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,36,214,,,,,,1,
2005,3,Bahrain Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,32,198,,,,,,0,
2005,3,Bahrain Grand Prix,Jordan,Narain Karthikeyan,Tiago Monteiro,28,2,,,,,,0,
2005,3,Bahrain Grand Prix,Jordan,Tiago Monteiro,Narain Karthikeyan,28,2,,,,,,1,
2005,3,Bahrain Grand Prix,McLaren,Kimi Räikkönen,Pedro de la Rosa,25,70,3,5,6.0,4.0,1,0,1
2005,3,Bahrain Grand Prix,McLaren,Pedro de la Rosa,Kimi Räikkönen,34,61,5,3,4.0,6.0,0,1,0
2005,3,Bahrain Grand Prix,Minardi,Christijan Albers,Patrick Friesacher,25,2,13,12,0.0,0.0,0,1,1
2005,3,Bahrain Grand Prix,Minardi,Patrick Friesacher,Christijan Albers,24,2,12,13,0.0,0.0,1,0,1
2005,3,Bahrain Grand Prix,Red Bull,Christian Klien,David Coulthard,22,20,,,,,,1,
2005,3,Bahrain Grand Prix,Red Bull,David Coulthard,Christian Klien,34,177,,,,,,0,
2005,3,Bahrain Grand Prix,Renault,Fernando Alonso,Giancarlo Fisichella,23,53,,,,,,1,
2005,3,Bahrain Grand Prix,Renault,Giancarlo Fisichella,Fernando Alonso,32,144,,,,,,0,
2005,3,Bahrain Grand Prix,Sauber,Felipe Massa,Jacques Villeneuve,23,36,,,,,,1,
2005,3,Bahrain Grand Prix,Sauber,Jacques Villeneuve,Felipe Massa,33,136,,,,,,0,
2005,3,Bahrain Grand Prix,Toyota,Jarno Trulli,Ralf Schumacher,30,130,2,4,8.0,5.0,1,1,1
2005,3,Bahrain Grand Prix,Toyota,Ralf Schumacher,Jarno Trulli,29,129,4,2,5.0,8.0,0,0,0
2005,3,Bahrain Grand Prix,Williams,Mark Webber,Nick Heidfeld,28,52,,,,,,0,
2005,3,Bahrain Grand Prix,Williams,Nick Heidfeld,Mark Webber,27,86,,,,,,1,
2005,4,San Marino Grand Prix,BAR,Jenson Button,Takuma Sato,25,87,,,,,,1,
2005,4,San Marino Grand Prix,BAR,Takuma Sato,Jenson Button,28,38,,,,,,0,
2005,4,San Marino Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,36,215,,,,,,0,
2005,4,San Marino Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,32,199,,,,,,1,
2005,4,San Marino Grand Prix,Jordan,Narain Karthikeyan,Tiago Monteiro,28,3,12,13,0.0,0.0,1,1,1
2005,4,San Marino Grand Prix,Jordan,Tiago Monteiro,Narain Karthikeyan,28,3,13,12,0.0,0.0,0,0,1
2005,4,San Marino Grand Prix,McLaren,Alexander Wurz,Kimi Räikkönen,31,52,,,,,,0,
2005,4,San Marino Grand Prix,McLaren,Kimi Räikkönen,Alexander Wurz,25,71,,,,,,1,
2005,4,San Marino Grand Prix,Red Bull,David Coulthard,Vitantonio Liuzzi,34,178,11,8,0.0,1.0,0,1,0
2005,4,San Marino Grand Prix,Red Bull,Vitantonio Liuzzi,David Coulthard,24,0,8,11,1.0,0.0,1,0,1
2005,4,San Marino Grand Prix,Renault,Fernando Alonso,Giancarlo Fisichella,23,54,,,,,,1,
2005,4,San Marino Grand Prix,Renault,Giancarlo Fisichella,Fernando Alonso,32,145,,,,,,0,
2005,4,San Marino Grand Prix,Sauber,Felipe Massa,Jacques Villeneuve,23,37,10,4,0.0,5.0,0,1,0
2005,4,San Marino Grand Prix,Sauber,Jacques Villeneuve,Felipe Massa,34,137,4,10,5.0,0.0,1,0,1
2005,4,San Marino Grand Prix,Toyota,Jarno Trulli,Ralf Schumacher,30,131,5,9,4.0,0.0,1,1,1
2005,4,San Marino Grand Prix,Toyota,Ralf Schumacher,Jarno Trulli,29,130,9,5,0.0,4.0,0,0,0
2005,4,San Marino Grand Prix,Williams,Mark Webber,Nick Heidfeld,28,53,7,6,2.0,3.0,0,1,1
2005,4,San Marino Grand Prix,Williams,Nick Heidfeld,Mark Webber,27,87,6,7,3.0,2.0,1,0,1
2005,5,Spanish Grand Prix,Jordan,Narain Karthikeyan,Tiago Monteiro,28,4,13,12,0.0,0.0,0,1,1
2005,5,Spanish Grand Prix,Jordan,Tiago Monteiro,Narain Karthikeyan,28,4,12,13,0.0,0.0,1,0,1
2005,5,Spanish Grand Prix,McLaren,Juan Pablo Montoya,Kimi Räikkönen,29,70,7,1,2.0,10.0,0,0,0
2005,5,Spanish Grand Prix,McLaren,Kimi Räikkönen,Juan Pablo Montoya,25,72,1,7,10.0,2.0,1,1,1
2005,5,Spanish Grand Prix,Minardi,Christijan Albers,Patrick Friesacher,26,4,,,,,,1,
2005,5,Spanish Grand Prix,Minardi,Patrick Friesacher,Christijan Albers,24,4,,,,,,0,
2005,5,Spanish Grand Prix,Red Bull,David Coulthard,Vitantonio Liuzzi,34,179,,,,,,1,
2005,5,Spanish Grand Prix,Red Bull,Vitantonio Liuzzi,David Coulthard,24,1,,,,,,0,
2005,5,Spanish Grand Prix,Renault,Fernando Alonso,Giancarlo Fisichella,23,55,2,5,8.0,4.0,1,1,1
2005,5,Spanish Grand Prix,Renault,Giancarlo Fisichella,Fernando Alonso,32,146,5,2,4.0,8.0,0,0,0
2005,5,Spanish Grand Prix,Sauber,Felipe Massa,Jacques Villeneuve,24,38,,,,,,1,
2005,5,Spanish Grand Prix,Sauber,Jacques Villeneuve,Felipe Massa,34,138,,,,,,0,
2005,5,Spanish Grand Prix,Toyota,Jarno Trulli,Ralf Schumacher,30,132,3,4,6.0,5.0,1,0,1
2005,5,Spanish Grand Prix,Toyota,Ralf Schumacher,Jarno Trulli,29,131,4,3,5.0,6.0,0,1,1
2005,5,Spanish Grand Prix,Williams,Mark Webber,Nick Heidfeld,28,54,6,10,3.0,0.0,1,,1
2005,5,Spanish Grand Prix,Williams,Nick Heidfeld,Mark Webber,27,88,10,6,0.0,3.0,0,,0
2005,6,Monaco Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,36,217,7,8,2.0,1.0,1,1,1
2005,6,Monaco Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,32,201,8,7,1.0,2.0,0,0,1
2005,6,Monaco Grand Prix,Jordan,Narain Karthikeyan,Tiago Monteiro,28,5,,,,,,0,
2005,6,Monaco Grand Prix,Jordan,Tiago Monteiro,Narain Karthikeyan,28,5,,,,,,1,
2005,6,Monaco Grand Prix,McLaren,Juan Pablo Montoya,Kimi Räikkönen,29,71,5,1,4.0,10.0,0,,0
2005,6,Monaco Grand Prix,McLaren,Kimi Räikkönen,Juan Pablo Montoya,25,73,1,5,10.0,4.0,1,,1
2005,6,Monaco Grand Prix,Minardi,Christijan Albers,Patrick Friesacher,26,5,,,,,,0,
2005,6,Monaco Grand Prix,Minardi,Patrick Friesacher,Christijan Albers,24,5,,,,,,1,
2005,6,Monaco Grand Prix,Red Bull,David Coulthard,Vitantonio Liuzzi,34,180,,,,,,1,
2005,6,Monaco Grand Prix,Red Bull,Vitantonio Liuzzi,David Coulthard,24,2,,,,,,0,
2005,6,Monaco Grand Prix,Renault,Fernando Alonso,Giancarlo Fisichella,23,56,4,12,5.0,0.0,1,1,1
2005,6,Monaco Grand Prix,Renault,Giancarlo Fisichella,Fernando Alonso,32,147,12,4,0.0,5.0,0,0,0
2005,6,Monaco Grand Prix,Sauber,Felipe Massa,Jacques Villeneuve,24,39,9,11,0.0,0.0,1,0,1
2005,6,Monaco Grand Prix,Sauber,Jacques Villeneuve,Felipe Massa,34,139,11,9,0.0,0.0,0,1,0
2005,6,Monaco Grand Prix,Toyota,Jarno Trulli,Ralf Schumacher,30,133,10,6,0.0,3.0,0,,0
2005,6,Monaco Grand Prix,Toyota,Ralf Schumacher,Jarno Trulli,29,132,6,10,3.0,0.0,1,,1
2005,6,Monaco Grand Prix,Williams,Mark Webber,Nick Heidfeld,28,55,3,2,6.0,8.0,0,1,1
2005,6,Monaco Grand Prix,Williams,Nick Heidfeld,Mark Webber,28,89,2,3,8.0,6.0,1,0,1
2005,7,European Grand Prix,BAR,Jenson Button,Takuma Sato,25,88,10,12,0.0,0.0,1,1,1
2005,7,European Grand Prix,BAR,Takuma Sato,Jenson Button,28,39,12,10,0.0,0.0,0,0,0
2005,7,European Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,36,218,5,3,4.0,6.0,0,0,0
2005,7,European Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,33,202,3,5,6.0,4.0,1,1,1
2005,7,European Grand Prix,Jordan,Narain Karthikeyan,Tiago Monteiro,28,6,16,15,0.0,0.0,0,0,1
2005,7,European Grand Prix,Jordan,Tiago Monteiro,Narain Karthikeyan,28,6,15,16,0.0,0.0,1,1,1
2005,7,European Grand Prix,McLaren,Juan Pablo Montoya,Kimi Räikkönen,29,72,,,,,,0,
2005,7,European Grand Prix,McLaren,Kimi Räikkönen,Juan Pablo Montoya,25,74,,,,,,1,
2005,7,European Grand Prix,Minardi,Christijan Albers,Patrick Friesacher,26,6,17,18,0.0,0.0,1,0,1
2005,7,European Grand Prix,Minardi,Patrick Friesacher,Christijan Albers,24,6,18,17,0.0,0.0,0,1,1
2005,7,European Grand Prix,Red Bull,David Coulthard,Vitantonio Liuzzi,34,181,4,9,5.0,0.0,1,1,1
2005,7,European Grand Prix,Red Bull,Vitantonio Liuzzi,David Coulthard,24,3,9,4,0.0,5.0,0,0,0
2005,7,European Grand Prix,Renault,Fernando Alonso,Giancarlo Fisichella,23,57,1,6,10.0,3.0,1,1,1
2005,7,European Grand Prix,Renault,Giancarlo Fisichella,Fernando Alonso,32,148,6,1,3.0,10.0,0,0,0
2005,7,European Grand Prix,Sauber,Felipe Massa,Jacques Villeneuve,24,40,14,13,0.0,0.0,0,1,1
2005,7,European Grand Prix,Sauber,Jacques Villeneuve,Felipe Massa,34,140,13,14,0.0,0.0,1,0,1
2005,7,European Grand Prix,Toyota,Jarno Trulli,Ralf Schumacher,30,134,,,,,,1,
2005,7,European Grand Prix,Toyota,Ralf Schumacher,Jarno Trulli,29,133,,,,,,0,
2005,7,European Grand Prix,Williams,Mark Webber,Nick Heidfeld,28,56,,,,,,0,
2005,7,European Grand Prix,Williams,Nick Heidfeld,Mark Webber,28,90,,,,,,1,
2005,8,Canadian Grand Prix,BAR,Jenson Button,Takuma Sato,25,89,,,,,,1,
2005,8,Canadian Grand Prix,BAR,Takuma Sato,Jenson Button,28,40,,,,,,0,
2005,8,Canadian Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,36,219,2,3,8.0,6.0,1,,1
2005,8,Canadian Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,33,203,3,2,6.0,8.0,0,,1
2005,8,Canadian Grand Prix,Jordan,Narain Karthikeyan,Tiago Monteiro,28,7,,,,,,1,
2005,8,Canadian Grand Prix,Jordan,Tiago Monteiro,Narain Karthikeyan,28,7,,,,,,0,
2005,8,Canadian Grand Prix,McLaren,Juan Pablo Montoya,Kimi Räikkönen,29,73,,,,,,1,
2005,8,Canadian Grand Prix,McLaren,Kimi Räikkönen,Juan Pablo Montoya,25,75,,,,,,0,
2005,8,Canadian Grand Prix,Minardi,Christijan Albers,Patrick Friesacher,26,7,,,,,,1,
2005,8,Canadian Grand Prix,Minardi,Patrick Friesacher,Christijan Albers,24,7,,,,,,0,
2005,8,Canadian Grand Prix,Red Bull,Christian Klien,David Coulthard,22,20,8,7,1.0,2.0,0,0,1
2005,8,Canadian Grand Prix,Red Bull,David Coulthard,Christian Klien,34,182,7,8,2.0,1.0,1,1,1
2005,8,Canadian Grand Prix,Renault,Fernando Alonso,Giancarlo Fisichella,23,58,,,,,,1,
2005,8,Canadian Grand Prix,Renault,Giancarlo Fisichella,Fernando Alonso,32,149,,,,,,0,
2005,8,Canadian Grand Prix,Sauber,Felipe Massa,Jacques Villeneuve,24,41,4,9,5.0,0.0,1,0,1
2005,8,Canadian Grand Prix,Sauber,Jacques Villeneuve,Felipe Massa,34,141,9,4,0.0,5.0,0,1,0
2005,8,Canadian Grand Prix,Toyota,Jarno Trulli,Ralf Schumacher,30,135,,,,,,1,
2005,8,Canadian Grand Prix,Toyota,Ralf Schumacher,Jarno Trulli,29,134,,,,,,0,
2005,8,Canadian Grand Prix,Williams,Mark Webber,Nick Heidfeld,28,57,,,,,,0,
2005,8,Canadian Grand Prix,Williams,Nick Heidfeld,Mark Webber,28,91,,,,,,1,
2005,9,United States Grand Prix,BAR,Jenson Button,Takuma Sato,25,90,,,,,,1,
2005,9,United States Grand Prix,BAR,Takuma Sato,Jenson Button,28,41,,,,,,0,
2005,9,United States Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,36,220,1,2,10.0,8.0,1,1,1
2005,9,United States Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,33,204,2,1,8.0,10.0,0,0,1
2005,9,United States Grand Prix,Jordan,Narain Karthikeyan,Tiago Monteiro,28,8,4,3,5.0,6.0,0,0,1
2005,9,United States Grand Prix,Jordan,Tiago Monteiro,Narain Karthikeyan,28,8,3,4,6.0,5.0,1,1,1
2005,9,United States Grand Prix,McLaren,Juan Pablo Montoya,Kimi Räikkönen,29,74,,,,,,0,
2005,9,United States Grand Prix,McLaren,Kimi Räikkönen,Juan Pablo Montoya,25,76,,,,,,1,
2005,9,United States Grand Prix,Minardi,Christijan Albers,Patrick Friesacher,26,8,5,6,4.0,3.0,1,1,1
2005,9,United States Grand Prix,Minardi,Patrick Friesacher,Christijan Albers,24,8,6,5,3.0,4.0,0,0,1
2005,9,United States Grand Prix,Red Bull,Christian Klien,David Coulthard,22,21,,,,,,1,
2005,9,United States Grand Prix,Red Bull,David Coulthard,Christian Klien,34,183,,,,,,0,
2005,9,United States Grand Prix,Renault,Fernando Alonso,Giancarlo Fisichella,23,59,,,,,,0,
2005,9,United States Grand Prix,Renault,Giancarlo Fisichella,Fernando Alonso,32,150,,,,,,1,
2005,9,United States Grand Prix,Sauber,Felipe Massa,Jacques Villeneuve,24,42,,,,,,1,
2005,9,United States Grand Prix,Sauber,Jacques Villeneuve,Felipe Massa,34,142,,,,,,0,
2005,9,United States Grand Prix,Toyota,Jarno Trulli,Ricardo Zonta,30,136,,,,,,1,
2005,9,United States Grand Prix,Toyota,Ricardo Zonta,Jarno Trulli,29,36,,,,,,0,
2005,9,United States Grand Prix,Williams,Mark Webber,Nick Heidfeld,28,58,,,,,,1,
2005,9,United States Grand Prix,Williams,Nick Heidfeld,Mark Webber,28,92,,,,,,0,
2005,10,French Grand Prix,BAR,Jenson Button,Takuma Sato,25,90,4,11,5.0,0.0,1,0,1
2005,10,French Grand Prix,BAR,Takuma Sato,Jenson Button,28,41,11,4,0.0,5.0,0,1,0
2005,10,French Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,36,221,3,9,6.0,0.0,1,1,1
2005,10,French Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,33,205,9,3,0.0,6.0,0,0,0
2005,10,French Grand Prix,Jordan,Narain Karthikeyan,Tiago Monteiro,28,9,15,13,0.0,0.0,0,1,0
2005,10,French Grand Prix,Jordan,Tiago Monteiro,Narain Karthikeyan,28,9,13,15,0.0,0.0,1,0,1
2005,10,French Grand Prix,McLaren,Juan Pablo Montoya,Kimi Räikkönen,29,74,,,,,,0,
2005,10,French Grand Prix,McLaren,Kimi Räikkönen,Juan Pablo Montoya,25,76,,,,,,1,
2005,10,French Grand Prix,Minardi,Christijan Albers,Patrick Friesacher,26,9,,,,,,0,
2005,10,French Grand Prix,Minardi,Patrick Friesacher,Christijan Albers,24,9,,,,,,1,
2005,10,French Grand Prix,Red Bull,Christian Klien,David Coulthard,22,21,,,,,,0,
2005,10,French Grand Prix,Red Bull,David Coulthard,Christian Klien,34,183,,,,,,1,
2005,10,French Grand Prix,Renault,Fernando Alonso,Giancarlo Fisichella,23,59,1,6,10.0,3.0,1,1,1
2005,10,French Grand Prix,Renault,Giancarlo Fisichella,Fernando Alonso,32,150,6,1,3.0,10.0,0,0,0
2005,10,French Grand Prix,Sauber,Felipe Massa,Jacques Villeneuve,24,42,,,,,,1,
2005,10,French Grand Prix,Sauber,Jacques Villeneuve,Felipe Massa,34,142,,,,,,0,
2005,10,French Grand Prix,Toyota,Jarno Trulli,Ralf Schumacher,30,136,5,7,4.0,2.0,1,1,1
2005,10,French Grand Prix,Toyota,Ralf Schumacher,Jarno Trulli,30,135,7,5,2.0,4.0,0,0,0
2005,10,French Grand Prix,Williams,Mark Webber,Nick Heidfeld,28,58,12,14,0.0,0.0,1,1,1
2005,10,French Grand Prix,Williams,Nick Heidfeld,Mark Webber,28,92,14,12,0.0,0.0,0,0,0
2005,11,British Grand Prix,BAR,Jenson Button,Takuma Sato,25,91,5,16,4.0,0.0,1,1,1
2005,11,British Grand Prix,BAR,Takuma Sato,Jenson Button,28,42,16,5,0.0,4.0,0,0,0
2005,11,British Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,36,222,6,7,3.0,2.0,1,0,1
2005,11,British Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,33,206,7,6,2.0,3.0,0,1,1
2005,11,British Grand Prix,McLaren,Juan Pablo Montoya,Kimi Räikkönen,29,75,1,3,10.0,6.0,1,0,1
2005,11,British Grand Prix,McLaren,Kimi Räikkönen,Juan Pablo Montoya,25,77,3,1,6.0,10.0,0,1,0
2005,11,British Grand Prix,Minardi,Christijan Albers,Patrick Friesacher,26,10,18,19,0.0,0.0,1,1,1
2005,11,British Grand Prix,Minardi,Patrick Friesacher,Christijan Albers,24,10,19,18,0.0,0.0,0,0,1
2005,11,British Grand Prix,Red Bull,Christian Klien,David Coulthard,22,22,15,13,0.0,0.0,0,0,0
2005,11,British Grand Prix,Red Bull,David Coulthard,Christian Klien,34,184,13,15,0.0,0.0,1,1,1
2005,11,British Grand Prix,Renault,Fernando Alonso,Giancarlo Fisichella,23,60,2,4,8.0,5.0,1,1,1
2005,11,British Grand Prix,Renault,Giancarlo Fisichella,Fernando Alonso,32,151,4,2,5.0,8.0,0,0,0
2005,11,British Grand Prix,Sauber,Felipe Massa,Jacques Villeneuve,24,43,10,14,0.0,0.0,1,0,1
2005,11,British Grand Prix,Sauber,Jacques Villeneuve,Felipe Massa,34,143,14,10,0.0,0.0,0,1,0
2005,11,British Grand Prix,Toyota,Jarno Trulli,Ralf Schumacher,30,137,9,8,0.0,1.0,0,1,1
2005,11,British Grand Prix,Toyota,Ralf Schumacher,Jarno Trulli,30,136,8,9,1.0,0.0,1,0,1
2005,11,British Grand Prix,Williams,Mark Webber,Nick Heidfeld,28,59,11,12,0.0,0.0,1,1,1
2005,11,British Grand Prix,Williams,Nick Heidfeld,Mark Webber,28,93,12,11,0.0,0.0,0,0,1
2005,12,German Grand Prix,BAR,Jenson Button,Takuma Sato,25,92,3,12,6.0,0.0,1,1,1
2005,12,German Grand Prix,BAR,Takuma Sato,Jenson Button,28,43,12,3,0.0,6.0,0,0,0
2005,12,German Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,36,223,5,10,4.0,0.0,1,1,1
2005,12,German Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,33,207,10,5,0.0,4.0,0,0,0
2005,12,German Grand Prix,Jordan,Narain Karthikeyan,Tiago Monteiro,28,11,16,17,0.0,0.0,1,,1
2005,12,German Grand Prix,Jordan,Tiago Monteiro,Narain Karthikeyan,29,11,17,16,0.0,0.0,0,,1
2005,12,German Grand Prix,Minardi,Christijan Albers,Robert Doornbos,26,11,13,18,0.0,0.0,1,1,1
2005,12,German Grand Prix,Minardi,Robert Doornbos,Christijan Albers,23,0,18,13,0.0,0.0,0,0,0
2005,12,German Grand Prix,Red Bull,Christian Klien,David Coulthard,22,23,9,7,0.0,2.0,0,1,0
2005,12,German Grand Prix,Red Bull,David Coulthard,Christian Klien,34,185,7,9,2.0,0.0,1,0,1
2005,12,German Grand Prix,Renault,Fernando Alonso,Giancarlo Fisichella,23,61,1,4,10.0,5.0,1,1,1
2005,12,German Grand Prix,Renault,Giancarlo Fisichella,Fernando Alonso,32,152,4,1,5.0,10.0,0,0,0
2005,12,German Grand Prix,Sauber,Felipe Massa,Jacques Villeneuve,24,44,8,15,1.0,0.0,1,1,1
2005,12,German Grand Prix,Sauber,Jacques Villeneuve,Felipe Massa,34,144,15,8,0.0,1.0,0,0,0
2005,12,German Grand Prix,Toyota,Jarno Trulli,Ralf Schumacher,31,138,14,6,0.0,3.0,0,1,0
2005,12,German Grand Prix,Toyota,Ralf Schumacher,Jarno Trulli,30,137,6,14,3.0,0.0,1,0,1
2005,12,German Grand Prix,Williams,Mark Webber,Nick Heidfeld,28,60,19,11,0.0,0.0,0,1,0
2005,12,German Grand Prix,Williams,Nick Heidfeld,Mark Webber,28,94,11,19,0.0,0.0,1,0,1
2005,13,Hungarian Grand Prix,BAR,Jenson Button,Takuma Sato,25,93,5,8,4.0,1.0,1,1,1
2005,13,Hungarian Grand Prix,BAR,Takuma Sato,Jenson Button,28,44,8,5,1.0,4.0,0,0,0
2005,13,Hungarian Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,36,224,2,10,8.0,0.0,1,1,1
2005,13,Hungarian Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,33,208,10,2,0.0,8.0,0,0,0
2005,13,Hungarian Grand Prix,Jordan,Narain Karthikeyan,Tiago Monteiro,28,12,12,13,0.0,0.0,1,,1
2005,13,Hungarian Grand Prix,Jordan,Tiago Monteiro,Narain Karthikeyan,29,12,13,12,0.0,0.0,0,,1
2005,13,Hungarian Grand Prix,McLaren,Juan Pablo Montoya,Kimi Räikkönen,29,77,,,,,,1,
2005,13,Hungarian Grand Prix,McLaren,Kimi Räikkönen,Juan Pablo Montoya,25,79,,,,,,0,
2005,13,Hungarian Grand Prix,Minardi,Christijan Albers,Robert Doornbos,26,12,,,,,,1,
2005,13,Hungarian Grand Prix,Minardi,Robert Doornbos,Christijan Albers,23,1,,,,,,0,
2005,13,Hungarian Grand Prix,Red Bull,Christian Klien,David Coulthard,22,24,,,,,,1,
2005,13,Hungarian Grand Prix,Red Bull,David Coulthard,Christian Klien,34,186,,,,,,0,
2005,13,Hungarian Grand Prix,Renault,Fernando Alonso,Giancarlo Fisichella,24,62,11,9,0.0,0.0,0,1,0
2005,13,Hungarian Grand Prix,Renault,Giancarlo Fisichella,Fernando Alonso,32,153,9,11,0.0,0.0,1,0,1
2005,13,Hungarian Grand Prix,Sauber,Felipe Massa,Jacques Villeneuve,24,45,,,,,,1,
2005,13,Hungarian Grand Prix,Sauber,Jacques Villeneuve,Felipe Massa,34,145,,,,,,0,
2005,13,Hungarian Grand Prix,Toyota,Jarno Trulli,Ralf Schumacher,31,139,4,3,5.0,6.0,0,1,1
2005,13,Hungarian Grand Prix,Toyota,Ralf Schumacher,Jarno Trulli,30,138,3,4,6.0,5.0,1,0,1
2005,13,Hungarian Grand Prix,Williams,Mark Webber,Nick Heidfeld,28,61,7,6,2.0,3.0,0,0,1
2005,13,Hungarian Grand Prix,Williams,Nick Heidfeld,Mark Webber,28,95,6,7,3.0,2.0,1,1,1
2005,14,Turkish Grand Prix,BAR,Jenson Button,Takuma Sato,25,94,5,9,4.0,0.0,1,1,1
2005,14,Turkish Grand Prix,BAR,Takuma Sato,Jenson Button,28,45,9,5,0.0,4.0,0,0,0
2005,14,Turkish Grand Prix,Jordan,Narain Karthikeyan,Tiago Monteiro,28,13,14,15,0.0,0.0,1,,1
2005,14,Turkish Grand Prix,Jordan,Tiago Monteiro,Narain Karthikeyan,29,13,15,14,0.0,0.0,0,,1
2005,14,Turkish Grand Prix,McLaren,Juan Pablo Montoya,Kimi Räikkönen,29,78,3,1,6.0,10.0,0,0,0
2005,14,Turkish Grand Prix,McLaren,Kimi Räikkönen,Juan Pablo Montoya,25,80,1,3,10.0,6.0,1,1,1
2005,14,Turkish Grand Prix,Red Bull,Christian Klien,David Coulthard,22,25,8,7,1.0,2.0,0,1,1
2005,14,Turkish Grand Prix,Red Bull,David Coulthard,Christian Klien,34,187,7,8,2.0,1.0,1,0,1
2005,14,Turkish Grand Prix,Renault,Fernando Alonso,Giancarlo Fisichella,24,63,2,4,8.0,5.0,1,0,1
2005,14,Turkish Grand Prix,Renault,Giancarlo Fisichella,Fernando Alonso,32,154,4,2,5.0,8.0,0,1,0
2005,14,Turkish Grand Prix,Toyota,Jarno Trulli,Ralf Schumacher,31,140,6,12,3.0,0.0,1,1,1
2005,14,Turkish Grand Prix,Toyota,Ralf Schumacher,Jarno Trulli,30,139,12,6,0.0,3.0,0,0,0
2005,14,Turkish Grand Prix,Williams,Mark Webber,Nick Heidfeld,28,62,,,,,,0,
2005,14,Turkish Grand Prix,Williams,Nick Heidfeld,Mark Webber,28,96,,,,,,1,
2005,15,Italian Grand Prix,BAR,Jenson Button,Takuma Sato,25,95,8,16,1.0,0.0,1,1,1
2005,15,Italian Grand Prix,BAR,Takuma Sato,Jenson Button,28,46,16,8,0.0,1.0,0,0,0
2005,15,Italian Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,36,226,10,12,0.0,0.0,1,1,1
2005,15,Italian Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,33,210,12,10,0.0,0.0,0,0,0
2005,15,Italian Grand Prix,Jordan,Narain Karthikeyan,Tiago Monteiro,28,14,20,17,0.0,0.0,0,0,0
2005,15,Italian Grand Prix,Jordan,Tiago Monteiro,Narain Karthikeyan,29,14,17,20,0.0,0.0,1,1,1
2005,15,Italian Grand Prix,McLaren,Juan Pablo Montoya,Kimi Räikkönen,29,79,1,4,10.0,5.0,1,0,1
2005,15,Italian Grand Prix,McLaren,Kimi Räikkönen,Juan Pablo Montoya,25,81,4,1,5.0,10.0,0,1,0
2005,15,Italian Grand Prix,Minardi,Christijan Albers,Robert Doornbos,26,14,19,18,0.0,0.0,0,0,1
2005,15,Italian Grand Prix,Minardi,Robert Doornbos,Christijan Albers,23,3,18,19,0.0,0.0,1,1,1
2005,15,Italian Grand Prix,Red Bull,Christian Klien,David Coulthard,22,26,13,15,0.0,0.0,1,0,1
2005,15,Italian Grand Prix,Red Bull,David Coulthard,Christian Klien,34,188,15,13,0.0,0.0,0,1,0
2005,15,Italian Grand Prix,Renault,Fernando Alonso,Giancarlo Fisichella,24,64,2,3,8.0,6.0,1,1,1
2005,15,Italian Grand Prix,Renault,Giancarlo Fisichella,Fernando Alonso,32,155,3,2,6.0,8.0,0,0,1
2005,15,Italian Grand Prix,Sauber,Felipe Massa,Jacques Villeneuve,24,47,9,11,0.0,0.0,1,0,1
2005,15,Italian Grand Prix,Sauber,Jacques Villeneuve,Felipe Massa,34,147,11,9,0.0,0.0,0,1,0
2005,15,Italian Grand Prix,Toyota,Jarno Trulli,Ralf Schumacher,31,141,5,6,4.0,3.0,1,1,1
2005,15,Italian Grand Prix,Toyota,Ralf Schumacher,Jarno Trulli,30,140,6,5,3.0,4.0,0,0,1
2005,15,Italian Grand Prix,Williams,Antônio Pizzonia,Mark Webber,24,15,7,14,2.0,0.0,1,0,1
2005,15,Italian Grand Prix,Williams,Mark Webber,Antônio Pizzonia,29,63,14,7,0.0,2.0,0,1,0
2005,16,Belgian Grand Prix,BAR,Jenson Button,Takuma Sato,25,96,,,,,,1,
2005,16,Belgian Grand Prix,BAR,Takuma Sato,Jenson Button,28,47,,,,,,0,
2005,16,Belgian Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,36,227,,,,,,1,
2005,16,Belgian Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,33,211,,,,,,0,
2005,16,Belgian Grand Prix,Jordan,Narain Karthikeyan,Tiago Monteiro,28,15,11,8,0.0,1.0,0,0,0
2005,16,Belgian Grand Prix,Jordan,Tiago Monteiro,Narain Karthikeyan,29,15,8,11,1.0,0.0,1,1,1
2005,16,Belgian Grand Prix,McLaren,Juan Pablo Montoya,Kimi Räikkönen,29,80,,,,,,1,
2005,16,Belgian Grand Prix,McLaren,Kimi Räikkönen,Juan Pablo Montoya,25,82,,,,,,0,
2005,16,Belgian Grand Prix,Minardi,Christijan Albers,Robert Doornbos,26,15,12,13,0.0,0.0,1,0,1
2005,16,Belgian Grand Prix,Minardi,Robert Doornbos,Christijan Albers,23,4,13,12,0.0,0.0,0,1,1
2005,16,Belgian Grand Prix,Red Bull,Christian Klien,David Coulthard,22,27,,,,,,0,
2005,16,Belgian Grand Prix,Red Bull,David Coulthard,Christian Klien,34,189,,,,,,1,
2005,16,Belgian Grand Prix,Renault,Fernando Alonso,Giancarlo Fisichella,24,65,,,,,,0,
2005,16,Belgian Grand Prix,Renault,Giancarlo Fisichella,Fernando Alonso,32,156,,,,,,1,
2005,16,Belgian Grand Prix,Sauber,Felipe Massa,Jacques Villeneuve,24,48,10,6,0.0,3.0,0,1,0
2005,16,Belgian Grand Prix,Sauber,Jacques Villeneuve,Felipe Massa,34,148,6,10,3.0,0.0,1,0,1
2005,16,Belgian Grand Prix,Toyota,Jarno Trulli,Ralf Schumacher,31,142,,,,,,1,
2005,16,Belgian Grand Prix,Toyota,Ralf Schumacher,Jarno Trulli,30,141,,,,,,0,
2005,16,Belgian Grand Prix,Williams,Antônio Pizzonia,Mark Webber,25,16,,,,,,0,
2005,16,Belgian Grand Prix,Williams,Mark Webber,Antônio Pizzonia,29,64,,,,,,1,
2005,17,Brazilian Grand Prix,BAR,Jenson Button,Takuma Sato,25,97,7,10,2.0,0.0,1,,1
2005,17,Brazilian Grand Prix,BAR,Takuma Sato,Jenson Button,28,48,10,7,0.0,2.0,0,,0
2005,17,Brazilian Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,36,228,4,6,5.0,3.0,1,1,1
2005,17,Brazilian Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,33,212,6,4,3.0,5.0,0,0,0
2005,17,Brazilian Grand Prix,Jordan,Narain Karthikeyan,Tiago Monteiro,28,16,,,,,,0,
2005,17,Brazilian Grand Prix,Jordan,Tiago Monteiro,Narain Karthikeyan,29,16,,,,,,1,
2005,17,Brazilian Grand Prix,McLaren,Juan Pablo Montoya,Kimi Räikkönen,30,81,1,2,10.0,8.0,1,1,1
2005,17,Brazilian Grand Prix,McLaren,Kimi Räikkönen,Juan Pablo Montoya,25,83,2,1,8.0,10.0,0,0,1
2005,17,Brazilian Grand Prix,Red Bull,Christian Klien,David Coulthard,22,28,,,,,,1,
2005,17,Brazilian Grand Prix,Red Bull,David Coulthard,Christian Klien,34,190,,,,,,0,
2005,17,Brazilian Grand Prix,Renault,Fernando Alonso,Giancarlo Fisichella,24,66,3,5,6.0,4.0,1,1,1
2005,17,Brazilian Grand Prix,Renault,Giancarlo Fisichella,Fernando Alonso,32,157,5,3,4.0,6.0,0,0,0
2005,17,Brazilian Grand Prix,Sauber,Felipe Massa,Jacques Villeneuve,24,49,11,12,0.0,0.0,1,1,1
2005,17,Brazilian Grand Prix,Sauber,Jacques Villeneuve,Felipe Massa,34,149,12,11,0.0,0.0,0,0,1
2005,17,Brazilian Grand Prix,Toyota,Jarno Trulli,Ralf Schumacher,31,143,13,8,0.0,1.0,0,1,0
2005,17,Brazilian Grand Prix,Toyota,Ralf Schumacher,Jarno Trulli,30,142,8,13,1.0,0.0,1,0,1
2005,17,Brazilian Grand Prix,Williams,Antônio Pizzonia,Mark Webber,25,17,,,,,,0,
2005,17,Brazilian Grand Prix,Williams,Mark Webber,Antônio Pizzonia,29,65,,,,,,1,
2005,18,Japanese Grand Prix,BAR,Jenson Button,Takuma Sato,25,98,,,,,,1,
2005,18,Japanese Grand Prix,BAR,Takuma Sato,Jenson Button,28,49,,,,,,0,
2005,18,Japanese Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,36,229,7,11,2.0,0.0,1,0,1
2005,18,Japanese Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,33,213,11,7,0.0,2.0,0,1,0
2005,18,Japanese Grand Prix,Jordan,Narain Karthikeyan,Tiago Monteiro,28,17,15,13,0.0,0.0,0,,0
2005,18,Japanese Grand Prix,Jordan,Tiago Monteiro,Narain Karthikeyan,29,17,13,15,0.0,0.0,1,,1
2005,18,Japanese Grand Prix,Minardi,Christijan Albers,Robert Doornbos,26,17,16,14,0.0,0.0,0,1,0
2005,18,Japanese Grand Prix,Minardi,Robert Doornbos,Christijan Albers,24,6,14,16,0.0,0.0,1,0,1
2005,18,Japanese Grand Prix,Red Bull,Christian Klien,David Coulthard,22,29,9,6,0.0,3.0,0,1,0
2005,18,Japanese Grand Prix,Red Bull,David Coulthard,Christian Klien,34,191,6,9,3.0,0.0,1,0,1
2005,18,Japanese Grand Prix,Renault,Fernando Alonso,Giancarlo Fisichella,24,67,3,2,6.0,8.0,0,0,1
2005,18,Japanese Grand Prix,Renault,Giancarlo Fisichella,Fernando Alonso,32,158,2,3,8.0,6.0,1,1,1
2005,18,Japanese Grand Prix,Sauber,Felipe Massa,Jacques Villeneuve,24,50,10,12,0.0,0.0,1,0,1
2005,18,Japanese Grand Prix,Sauber,Jacques Villeneuve,Felipe Massa,34,150,12,10,0.0,0.0,0,1,0
2005,18,Japanese Grand Prix,Williams,Antônio Pizzonia,Mark Webber,25,18,,,,,,0,
2005,18,Japanese Grand Prix,Williams,Mark Webber,Antônio Pizzonia,29,66,,,,,,1,
2005,19,Chinese Grand Prix,BAR,Jenson Button,Takuma Sato,25,99,,,,,,1,
2005,19,Chinese Grand Prix,BAR,Takuma Sato,Jenson Button,28,50,,,,,,0,
2005,19,Chinese Grand Prix,Ferrari,Michael Schumacher,Rubens Barrichello,36,230,,,,,,1,
2005,19,Chinese Grand Prix,Ferrari,Rubens Barrichello,Michael Schumacher,33,214,,,,,,0,
2005,19,Chinese Grand Prix,Jordan,Narain Karthikeyan,Tiago Monteiro,28,18,,,,,,1,
2005,19,Chinese Grand Prix,Jordan,Tiago Monteiro,Narain Karthikeyan,29,18,,,,,,0,
2005,19,Chinese Grand Prix,McLaren,Juan Pablo Montoya,Kimi Räikkönen,30,83,,,,,,0,
2005,19,Chinese Grand Prix,McLaren,Kimi Räikkönen,Juan Pablo Montoya,25,85,,,,,,1,
2005,19,Chinese Grand Prix,Minardi,Christijan Albers,Robert Doornbos,26,18,,,,,,1,
2005,19,Chinese Grand Prix,Minardi,Robert Doornbos,Christijan Albers,24,7,,,,,,0,
2005,19,Chinese Grand Prix,Red Bull,Christian Klien,David Coulthard,22,30,5,9,4.0,0.0,1,0,1
2005,19,Chinese Grand Prix,Red Bull,David Coulthard,Christian Klien,34,192,9,5,0.0,4.0,0,1,0
2005,19,Chinese Grand Prix,Renault,Fernando Alonso,Giancarlo Fisichella,24,68,1,4,10.0,5.0,1,1,1
2005,19,Chinese Grand Prix,Renault,Giancarlo Fisichella,Fernando Alonso,32,159,4,1,5.0,10.0,0,0,0
2005,19,Chinese Grand Prix,Sauber,Felipe Massa,Jacques Villeneuve,24,51,6,10,3.0,0.0,1,1,1
2005,19,Chinese Grand Prix,Sauber,Jacques Villeneuve,Felipe Massa,34,151,10,6,0.0,3.0,0,0,0
2005,19,Chinese Grand Prix,Toyota,Jarno Trulli,Ralf Schumacher,31,145,15,3,0.0,6.0,0,0,0
2005,19,Chinese Grand Prix,Toyota,Ralf Schumacher,Jarno Trulli,30,144,3,15,6.0,0.0,1,1,1
2005,19,Chinese Grand Prix,Williams,Antônio Pizzonia,Mark Webber,25,19,,,,,,0,
2005,19,Chinese Grand Prix,Williams,Mark Webber,Antônio Pizzonia,29,67,,,,,,1,
2006,1,Bahrain Grand Prix,BMW Sauber,Jacques Villeneuve,Nick Heidfeld,34,152,,,,,,0,
2006,1,Bahrain Grand Prix,BMW Sauber,Nick Heidfeld,Jacques Villeneuve,28,97,,,,,,1,
2006,1,Bahrain Grand Prix,Ferrari,Felipe Massa,Michael Schumacher,24,52,9,2,0.0,8.0,0,0,0
2006,1,Bahrain Grand Prix,Ferrari,Michael Schumacher,Felipe Massa,37,231,2,9,8.0,0.0,1,1,1
2006,1,Bahrain Grand Prix,Honda,Jenson Button,Rubens Barrichello,26,100,4,15,5.0,0.0,1,1,1
2006,1,Bahrain Grand Prix,Honda,Rubens Barrichello,Jenson Button,33,215,15,4,0.0,5.0,0,0,0
2006,1,Bahrain Grand Prix,MF1,Christijan Albers,Tiago Monteiro,26,19,,,,,,1,
2006,1,Bahrain Grand Prix,MF1,Tiago Monteiro,Christijan Albers,29,19,,,,,,0,
2006,1,Bahrain Grand Prix,McLaren,Juan Pablo Montoya,Kimi Räikkönen,30,84,5,3,4.0,6.0,0,,0
2006,1,Bahrain Grand Prix,McLaren,Kimi Räikkönen,Juan Pablo Montoya,26,86,3,5,6.0,4.0,1,,1
2006,1,Bahrain Grand Prix,Red Bull,Christian Klien,David Coulthard,23,31,8,10,1.0,0.0,1,1,1
2006,1,Bahrain Grand Prix,Red Bull,David Coulthard,Christian Klien,34,193,10,8,0.0,1.0,0,0,0
2006,1,Bahrain Grand Prix,Renault,Fernando Alonso,Giancarlo Fisichella,24,69,,,,,,1,
2006,1,Bahrain Grand Prix,Renault,Giancarlo Fisichella,Fernando Alonso,33,160,,,,,,0,
2006,1,Bahrain Grand Prix,Super Aguri,Takuma Sato,Yuji Ide,29,51,,,,,,1,
2006,1,Bahrain Grand Prix,Super Aguri,Yuji Ide,Takuma Sato,31,0,,,,,,0,
2006,1,Bahrain Grand Prix,Toro Rosso,Scott Speed,Vitantonio Liuzzi,23,0,13,11,0.0,0.0,0,0,0
2006,1,Bahrain Grand Prix,Toro Rosso,Vitantonio Liuzzi,Scott Speed,25,4,11,13,0.0,0.0,1,1,1
2006,1,Bahrain Grand Prix,Toyota,Jarno Trulli,Ralf Schumacher,31,146,16,14,0.0,0.0,0,1,0
2006,1,Bahrain Grand Prix,Toyota,Ralf Schumacher,Jarno Trulli,30,145,14,16,0.0,0.0,1,0,1
2006,1,Bahrain Grand Prix,Williams,Mark Webber,Nico Rosberg,29,68,6,7,3.0,2.0,1,1,1
2006,1,Bahrain Grand Prix,Williams,Nico Rosberg,Mark Webber,20,0,7,6,2.0,3.0,0,0,1
2006,2,Malaysian Grand Prix,BMW Sauber,Jacques Villeneuve,Nick Heidfeld,34,153,,,,,,1,
2006,2,Malaysian Grand Prix,BMW Sauber,Nick Heidfeld,Jacques Villeneuve,28,98,,,,,,0,
2006,2,Malaysian Grand Prix,Ferrari,Felipe Massa,Michael Schumacher,24,53,5,6,4.0,3.0,1,0,1
2006,2,Malaysian Grand Prix,Ferrari,Michael Schumacher,Felipe Massa,37,232,6,5,3.0,4.0,0,1,1
2006,2,Malaysian Grand Prix,Honda,Jenson Button,Rubens Barrichello,26,101,3,10,6.0,0.0,1,1,1
2006,2,Malaysian Grand Prix,Honda,Rubens Barrichello,Jenson Button,33,216,10,3,0.0,6.0,0,0,0
2006,2,Malaysian Grand Prix,MF1,Christijan Albers,Tiago Monteiro,26,20,12,13,0.0,0.0,1,1,1
2006,2,Malaysian Grand Prix,MF1,Tiago Monteiro,Christijan Albers,29,20,13,12,0.0,0.0,0,0,1
2006,2,Malaysian Grand Prix,McLaren,Juan Pablo Montoya,Kimi Räikkönen,30,85,,,,,,1,
2006,2,Malaysian Grand Prix,McLaren,Kimi Räikkönen,Juan Pablo Montoya,26,87,,,,,,0,
2006,2,Malaysian Grand Prix,Red Bull,Christian Klien,David Coulthard,23,32,,,,,,1,
2006,2,Malaysian Grand Prix,Red Bull,David Coulthard,Christian Klien,34,194,,,,,,0,
2006,2,Malaysian Grand Prix,Renault,Fernando Alonso,Giancarlo Fisichella,24,70,2,1,8.0,10.0,0,0,1
2006,2,Malaysian Grand Prix,Renault,Giancarlo Fisichella,Fernando Alonso,33,161,1,2,10.0,8.0,1,1,1
2006,2,Malaysian Grand Prix,Super Aguri,Takuma Sato,Yuji Ide,29,52,,,,,,1,
2006,2,Malaysian Grand Prix,Super Aguri,Yuji Ide,Takuma Sato,31,1,,,,,,0,
2006,2,Malaysian Grand Prix,Toro Rosso,Scott Speed,Vitantonio Liuzzi,23,1,,,,,,1,
2006,2,Malaysian Grand Prix,Toro Rosso,Vitantonio Liuzzi,Scott Speed,25,5,,,,,,0,
2006,2,Malaysian Grand Prix,Toyota,Jarno Trulli,Ralf Schumacher,31,147,9,8,0.0,1.0,0,0,1
2006,2,Malaysian Grand Prix,Toyota,Ralf Schumacher,Jarno Trulli,30,146,8,9,1.0,0.0,1,1,1
2006,2,Malaysian Grand Prix,Williams,Mark Webber,Nico Rosberg,29,69,,,,,,0,
2006,2,Malaysian Grand Prix,Williams,Nico Rosberg,Mark Webber,20,1,,,,,,1,
2006,3,Australian Grand Prix,BMW Sauber,Jacques Villeneuve,Nick Heidfeld,34,154,6,4,3.0,5.0,0,0,0
2006,3,Australian Grand Prix,BMW Sauber,Nick Heidfeld,Jacques Villeneuve,28,99,4,6,5.0,3.0,1,1,1
2006,3,Australian Grand Prix,Ferrari,Felipe Massa,Michael Schumacher,24,54,,,,,,0,
2006,3,Australian Grand Prix,Ferrari,Michael Schumacher,Felipe Massa,37,233,,,,,,1,
2006,3,Australian Grand Prix,Honda,Jenson Button,Rubens Barrichello,26,102,10,7,0.0,2.0,0,1,0
2006,3,Australian Grand Prix,Honda,Rubens Barrichello,Jenson Button,33,217,7,10,2.0,0.0,1,0,1
2006,3,Australian Grand Prix,MF1,Christijan Albers,Tiago Monteiro,26,21,,,,,,1,
2006,3,Australian Grand Prix,MF1,Tiago Monteiro,Christijan Albers,29,21,,,,,,0,
2006,3,Australian Grand Prix,McLaren,Juan Pablo Montoya,Kimi Räikkönen,30,86,,,,,,0,
2006,3,Australian Grand Prix,McLaren,Kimi Räikkönen,Juan Pablo Montoya,26,88,,,,,,1,
2006,3,Australian Grand Prix,Red Bull,Christian Klien,David Coulthard,23,33,,,,,,0,
2006,3,Australian Grand Prix,Red Bull,David Coulthard,Christian Klien,35,195,,,,,,1,
2006,3,Australian Grand Prix,Renault,Fernando Alonso,Giancarlo Fisichella,24,71,1,5,10.0,4.0,1,0,1
2006,3,Australian Grand Prix,Renault,Giancarlo Fisichella,Fernando Alonso,33,162,5,1,4.0,10.0,0,1,0
2006,3,Australian Grand Prix,Super Aguri,Takuma Sato,Yuji Ide,29,53,12,13,0.0,0.0,1,1,1
2006,3,Australian Grand Prix,Super Aguri,Yuji Ide,Takuma Sato,31,2,13,12,0.0,0.0,0,0,1
2006,3,Australian Grand Prix,Toro Rosso,Scott Speed,Vitantonio Liuzzi,23,2,,,,,,0,
2006,3,Australian Grand Prix,Toro Rosso,Vitantonio Liuzzi,Scott Speed,25,6,,,,,,1,
2006,3,Australian Grand Prix,Toyota,Jarno Trulli,Ralf Schumacher,31,148,,,,,,0,
2006,3,Australian Grand Prix,Toyota,Ralf Schumacher,Jarno Trulli,30,147,,,,,,1,
2006,3,Australian Grand Prix,Williams,Mark Webber,Nico Rosberg,29,70,,,,,,1,
2006,3,Australian Grand Prix,Williams,Nico Rosberg,Mark Webber,20,2,,,,,,0,
2006,4,San Marino Grand Prix,BMW Sauber,Jacques Villeneuve,Nick Heidfeld,35,155,12,13,0.0,0.0,1,1,1
2006,4,San Marino Grand Prix,BMW Sauber,Nick Heidfeld,Jacques Villeneuve,28,100,13,12,0.0,0.0,0,0,1
2006,4,San Marino Grand Prix,Ferrari,Felipe Massa,Michael Schumacher,24,55,4,1,5.0,10.0,0,0,0
2006,4,San Marino Grand Prix,Ferrari,Michael Schumacher,Felipe Massa,37,234,1,4,10.0,5.0,1,1,1
2006,4,San Marino Grand Prix,Honda,Jenson Button,Rubens Barrichello,26,103,7,10,2.0,0.0,1,1,1
2006,4,San Marino Grand Prix,Honda,Rubens Barrichello,Jenson Button,33,218,10,7,0.0,2.0,0,0,0
2006,4,San Marino Grand Prix,MF1,Christijan Albers,Tiago Monteiro,27,22,,,,,,0,
2006,4,San Marino Grand Prix,MF1,Tiago Monteiro,Christijan Albers,29,22,,,,,,1,
2006,4,San Marino Grand Prix,McLaren,Juan Pablo Montoya,Kimi Räikkönen,30,87,3,5,6.0,4.0,1,1,1
2006,4,San Marino Grand Prix,McLaren,Kimi Räikkönen,Juan Pablo Montoya,26,89,5,3,4.0,6.0,0,0,0
2006,4,San Marino Grand Prix,Red Bull,Christian Klien,David Coulthard,23,34,,,,,,0,
2006,4,San Marino Grand Prix,Red Bull,David Coulthard,Christian Klien,35,196,,,,,,1,
2006,4,San Marino Grand Prix,Renault,Fernando Alonso,Giancarlo Fisichella,24,72,2,8,8.0,1.0,1,1,1
2006,4,San Marino Grand Prix,Renault,Giancarlo Fisichella,Fernando Alonso,33,163,8,2,1.0,8.0,0,0,0
2006,4,San Marino Grand Prix,Super Aguri,Takuma Sato,Yuji Ide,29,54,,,,,,1,
2006,4,San Marino Grand Prix,Super Aguri,Yuji Ide,Takuma Sato,31,3,,,,,,0,
2006,4,San Marino Grand Prix,Toro Rosso,Scott Speed,Vitantonio Liuzzi,23,3,15,14,0.0,0.0,0,0,1
2006,4,San Marino Grand Prix,Toro Rosso,Vitantonio Liuzzi,Scott Speed,25,7,14,15,0.0,0.0,1,1,1
2006,4,San Marino Grand Prix,Toyota,Jarno Trulli,Ralf Schumacher,31,149,,,,,,0,
2006,4,San Marino Grand Prix,Toyota,Ralf Schumacher,Jarno Trulli,30,148,,,,,,1,
2006,4,San Marino Grand Prix,Williams,Mark Webber,Nico Rosberg,29,71,6,11,3.0,0.0,1,1,1
2006,4,San Marino Grand Prix,Williams,Nico Rosberg,Mark Webber,20,3,11,6,0.0,3.0,0,0,0
2006,5,European Grand Prix,BMW Sauber,Jacques Villeneuve,Nick Heidfeld,35,156,8,10,1.0,0.0,1,1,1
2006,5,European Grand Prix,BMW Sauber,Nick Heidfeld,Jacques Villeneuve,28,101,10,8,0.0,1.0,0,0,0
2006,5,European Grand Prix,Ferrari,Felipe Massa,Michael Schumacher,25,56,3,1,6.0,10.0,0,0,0
2006,5,European Grand Prix,Ferrari,Michael Schumacher,Felipe Massa,37,235,1,3,10.0,6.0,1,1,1
2006,5,European Grand Prix,Honda,Jenson Button,Rubens Barrichello,26,104,,,,,,0,
2006,5,European Grand Prix,Honda,Rubens Barrichello,Jenson Button,33,219,,,,,,1,
2006,5,European Grand Prix,MF1,Christijan Albers,Tiago Monteiro,27,23,13,12,0.0,0.0,0,1,1
2006,5,European Grand Prix,MF1,Tiago Monteiro,Christijan Albers,29,23,12,13,0.0,0.0,1,0,1
2006,5,European Grand Prix,McLaren,Juan Pablo Montoya,Kimi Räikkönen,30,88,,,,,,0,
2006,5,European Grand Prix,McLaren,Kimi Räikkönen,Juan Pablo Montoya,26,90,,,,,,1,
2006,5,European Grand Prix,Red Bull,Christian Klien,David Coulthard,23,35,,,,,,0,
2006,5,European Grand Prix,Red Bull,David Coulthard,Christian Klien,35,197,,,,,,1,
2006,5,European Grand Prix,Renault,Fernando Alonso,Giancarlo Fisichella,24,73,2,6,8.0,3.0,1,1,1
2006,5,European Grand Prix,Renault,Giancarlo Fisichella,Fernando Alonso,33,164,6,2,3.0,8.0,0,0,0
2006,5,European Grand Prix,Super Aguri,Franck Montagny,Takuma Sato,28,0,,,,,,0,
2006,5,European Grand Prix,Super Aguri,Takuma Sato,Franck Montagny,29,55,,,,,,1,
2006,5,European Grand Prix,Toro Rosso,Scott Speed,Vitantonio Liuzzi,23,4,,,,,,0,
2006,5,European Grand Prix,Toro Rosso,Vitantonio Liuzzi,Scott Speed,25,8,,,,,,1,
2006,5,European Grand Prix,Toyota,Jarno Trulli,Ralf Schumacher,31,150,,,,,,1,
2006,5,European Grand Prix,Toyota,Ralf Schumacher,Jarno Trulli,30,149,,,,,,0,
2006,5,European Grand Prix,Williams,Mark Webber,Nico Rosberg,29,72,,,,,,1,
2006,5,European Grand Prix,Williams,Nico Rosberg,Mark Webber,20,4,,,,,,0,
2006,6,Spanish Grand Prix,BMW Sauber,Jacques Villeneuve,Nick Heidfeld,35,157,12,8,0.0,1.0,0,0,0
2006,6,Spanish Grand Prix,BMW Sauber,Nick Heidfeld,Jacques Villeneuve,29,102,8,12,1.0,0.0,1,1,1
2006,6,Spanish Grand Prix,Ferrari,Felipe Massa,Michael Schumacher,25,57,4,2,5.0,8.0,0,0,0
2006,6,Spanish Grand Prix,Ferrari,Michael Schumacher,Felipe Massa,37,236,2,4,8.0,5.0,1,1,1
2006,6,Spanish Grand Prix,Honda,Jenson Button,Rubens Barrichello,26,105,6,7,3.0,2.0,1,0,1
2006,6,Spanish Grand Prix,Honda,Rubens Barrichello,Jenson Button,33,220,7,6,2.0,3.0,0,1,1
2006,6,Spanish Grand Prix,MF1,Christijan Albers,Tiago Monteiro,27,24,,,,,,0,
2006,6,Spanish Grand Prix,MF1,Tiago Monteiro,Christijan Albers,29,24,,,,,,1,
2006,6,Spanish Grand Prix,McLaren,Juan Pablo Montoya,Kimi Räikkönen,30,89,,,,,,0,
2006,6,Spanish Grand Prix,McLaren,Kimi Räikkönen,Juan Pablo Montoya,26,91,,,,,,1,
2006,6,Spanish Grand Prix,Red Bull,Christian Klien,David Coulthard,23,36,13,14,0.0,0.0,1,,1
2006,6,Spanish Grand Prix,Red Bull,David Coulthard,Christian Klien,35,198,14,13,0.0,0.0,0,,1
2006,6,Spanish Grand Prix,Renault,Fernando Alonso,Giancarlo Fisichella,24,74,1,3,10.0,6.0,1,1,1
2006,6,Spanish Grand Prix,Renault,Giancarlo Fisichella,Fernando Alonso,33,165,3,1,6.0,10.0,0,0,0
2006,6,Spanish Grand Prix,Super Aguri,Franck Montagny,Takuma Sato,28,1,,,,,,0,
2006,6,Spanish Grand Prix,Super Aguri,Takuma Sato,Franck Montagny,29,56,,,,,,1,
2006,6,Spanish Grand Prix,Toro Rosso,Scott Speed,Vitantonio Liuzzi,23,5,,,,,,0,
2006,6,Spanish Grand Prix,Toro Rosso,Vitantonio Liuzzi,Scott Speed,25,9,,,,,,1,
2006,6,Spanish Grand Prix,Toyota,Jarno Trulli,Ralf Schumacher,31,151,,,,,,0,
2006,6,Spanish Grand Prix,Toyota,Ralf Schumacher,Jarno Trulli,30,150,,,,,,1,
2006,6,Spanish Grand Prix,Williams,Mark Webber,Nico Rosberg,29,73,9,11,0.0,0.0,1,1,1
2006,6,Spanish Grand Prix,Williams,Nico Rosberg,Mark Webber,20,5,11,9,0.0,0.0,0,0,0
2006,7,Monaco Grand Prix,BMW Sauber,Jacques Villeneuve,Nick Heidfeld,35,158,14,7,0.0,2.0,0,1,0
2006,7,Monaco Grand Prix,BMW Sauber,Nick Heidfeld,Jacques Villeneuve,29,103,7,14,2.0,0.0,1,0,1
2006,7,Monaco Grand Prix,Ferrari,Felipe Massa,Michael Schumacher,25,58,9,5,0.0,4.0,0,,0
2006,7,Monaco Grand Prix,Ferrari,Michael Schumacher,Felipe Massa,37,237,5,9,4.0,0.0,1,,1
2006,7,Monaco Grand Prix,Honda,Jenson Button,Rubens Barrichello,26,106,11,4,0.0,5.0,0,0,0
2006,7,Monaco Grand Prix,Honda,Rubens Barrichello,Jenson Button,34,221,4,11,5.0,0.0,1,1,1
2006,7,Monaco Grand Prix,MF1,Christijan Albers,Tiago Monteiro,27,25,12,15,0.0,0.0,1,1,1
2006,7,Monaco Grand Prix,MF1,Tiago Monteiro,Christijan Albers,29,25,15,12,0.0,0.0,0,0,0
2006,7,Monaco Grand Prix,McLaren,Juan Pablo Montoya,Kimi Räikkönen,30,90,,,,,,0,
2006,7,Monaco Grand Prix,McLaren,Kimi Räikkönen,Juan Pablo Montoya,26,92,,,,,,1,
2006,7,Monaco Grand Prix,Red Bull,Christian Klien,David Coulthard,23,37,,,,,,0,
2006,7,Monaco Grand Prix,Red Bull,David Coulthard,Christian Klien,35,199,,,,,,1,
2006,7,Monaco Grand Prix,Renault,Fernando Alonso,Giancarlo Fisichella,24,75,1,6,10.0,3.0,1,1,1
2006,7,Monaco Grand Prix,Renault,Giancarlo Fisichella,Fernando Alonso,33,166,6,1,3.0,10.0,0,0,0
2006,7,Monaco Grand Prix,Super Aguri,Franck Montagny,Takuma Sato,28,2,,,,,,0,
2006,7,Monaco Grand Prix,Super Aguri,Takuma Sato,Franck Montagny,29,57,,,,,,1,
2006,7,Monaco Grand Prix,Toro Rosso,Scott Speed,Vitantonio Liuzzi,23,6,13,10,0.0,0.0,0,0,0
2006,7,Monaco Grand Prix,Toro Rosso,Vitantonio Liuzzi,Scott Speed,25,10,10,13,0.0,0.0,1,1,1
2006,7,Monaco Grand Prix,Toyota,Jarno Trulli,Ralf Schumacher,31,152,,,,,,1,
2006,7,Monaco Grand Prix,Toyota,Ralf Schumacher,Jarno Trulli,30,151,,,,,,0,
2006,7,Monaco Grand Prix,Williams,Mark Webber,Nico Rosberg,29,74,,,,,,1,
2006,7,Monaco Grand Prix,Williams,Nico Rosberg,Mark Webber,20,6,,,,,,0,
2006,8,British Grand Prix,BMW Sauber,Jacques Villeneuve,Nick Heidfeld,35,159,8,7,1.0,2.0,0,0,1
2006,8,British Grand Prix,BMW Sauber,Nick Heidfeld,Jacques Villeneuve,29,104,7,8,2.0,1.0,1,1,1
2006,8,British Grand Prix,Ferrari,Felipe Massa,Michael Schumacher,25,59,5,2,4.0,8.0,0,0,0
2006,8,British Grand Prix,Ferrari,Michael Schumacher,Felipe Massa,37,238,2,5,8.0,4.0,1,1,1
2006,8,British Grand Prix,Honda,Jenson Button,Rubens Barrichello,26,107,,,,,,0,
2006,8,British Grand Prix,Honda,Rubens Barrichello,Jenson Button,34,222,,,,,,1,
2006,8,British Grand Prix,MF1,Christijan Albers,Tiago Monteiro,27,26,15,16,0.0,0.0,1,0,1
2006,8,British Grand Prix,MF1,Tiago Monteiro,Christijan Albers,29,26,16,15,0.0,0.0,0,1,1
2006,8,British Grand Prix,McLaren,Juan Pablo Montoya,Kimi Räikkönen,30,91,6,3,3.0,6.0,0,0,0
2006,8,British Grand Prix,McLaren,Kimi Räikkönen,Juan Pablo Montoya,26,93,3,6,6.0,3.0,1,1,1
2006,8,British Grand Prix,Red Bull,Christian Klien,David Coulthard,23,38,14,12,0.0,0.0,0,0,0
2006,8,British Grand Prix,Red Bull,David Coulthard,Christian Klien,35,200,12,14,0.0,0.0,1,1,1
2006,8,British Grand Prix,Renault,Fernando Alonso,Giancarlo Fisichella,24,76,1,4,10.0,5.0,1,1,1
2006,8,British Grand Prix,Renault,Giancarlo Fisichella,Fernando Alonso,33,167,4,1,5.0,10.0,0,0,0
2006,8,British Grand Prix,Super Aguri,Franck Montagny,Takuma Sato,28,3,18,17,0.0,0.0,0,0,1
2006,8,British Grand Prix,Super Aguri,Takuma Sato,Franck Montagny,29,58,17,18,0.0,0.0,1,1,1
2006,8,British Grand Prix,Toro Rosso,Scott Speed,Vitantonio Liuzzi,23,7,,,,,,0,
2006,8,British Grand Prix,Toro Rosso,Vitantonio Liuzzi,Scott Speed,25,11,,,,,,1,
2006,8,British Grand Prix,Williams,Mark Webber,Nico Rosberg,29,75,,,,,,0,
2006,8,British Grand Prix,Williams,Nico Rosberg,Mark Webber,20,7,,,,,,1,
2006,9,Canadian Grand Prix,BMW Sauber,Jacques Villeneuve,Nick Heidfeld,35,160,,,,,,1,
2006,9,Canadian Grand Prix,BMW Sauber,Nick Heidfeld,Jacques Villeneuve,29,105,,,,,,0,
2006,9,Canadian Grand Prix,Ferrari,Felipe Massa,Michael Schumacher,25,60,5,2,4.0,8.0,0,0,0
2006,9,Canadian Grand Prix,Ferrari,Michael Schumacher,Felipe Massa,37,239,2,5,8.0,4.0,1,1,1
2006,9,Canadian Grand Prix,Honda,Jenson Button,Rubens Barrichello,26,108,,,,,,1,
2006,9,Canadian Grand Prix,Honda,Rubens Barrichello,Jenson Button,34,223,,,,,,0,
2006,9,Canadian Grand Prix,MF1,Christijan Albers,Tiago Monteiro,27,27,,,,,,0,
2006,9,Canadian Grand Prix,MF1,Tiago Monteiro,Christijan Albers,29,27,,,,,,1,
2006,9,Canadian Grand Prix,McLaren,Juan Pablo Montoya,Kimi Räikkönen,30,92,,,,,,0,
2006,9,Canadian Grand Prix,McLaren,Kimi Räikkönen,Juan Pablo Montoya,26,94,,,,,,1,
2006,9,Canadian Grand Prix,Red Bull,Christian Klien,David Coulthard,23,39,11,8,0.0,1.0,0,1,0
2006,9,Canadian Grand Prix,Red Bull,David Coulthard,Christian Klien,35,201,8,11,1.0,0.0,1,0,1
2006,9,Canadian Grand Prix,Renault,Fernando Alonso,Giancarlo Fisichella,24,77,1,4,10.0,5.0,1,1,1
2006,9,Canadian Grand Prix,Renault,Giancarlo Fisichella,Fernando Alonso,33,168,4,1,5.0,10.0,0,0,0
2006,9,Canadian Grand Prix,Super Aguri,Franck Montagny,Takuma Sato,28,4,,,,,,0,
2006,9,Canadian Grand Prix,Super Aguri,Takuma Sato,Franck Montagny,29,59,,,,,,1,
2006,9,Canadian Grand Prix,Toro Rosso,Scott Speed,Vitantonio Liuzzi,23,8,10,13,0.0,0.0,1,0,1
2006,9,Canadian Grand Prix,Toro Rosso,Vitantonio Liuzzi,Scott Speed,25,12,13,10,0.0,0.0,0,1,0
2006,9,Canadian Grand Prix,Toyota,Jarno Trulli,Ralf Schumacher,31,154,,,,,,1,
2006,9,Canadian Grand Prix,Toyota,Ralf Schumacher,Jarno Trulli,30,153,,,,,,0,
2006,9,Canadian Grand Prix,Williams,Mark Webber,Nico Rosberg,29,76,,,,,,0,
2006,9,Canadian Grand Prix,Williams,Nico Rosberg,Mark Webber,20,8,,,,,,1,
2006,10,United States Grand Prix,BMW Sauber,Jacques Villeneuve,Nick Heidfeld,35,161,,,,,,1,
2006,10,United States Grand Prix,BMW Sauber,Nick Heidfeld,Jacques Villeneuve,29,106,,,,,,0,
2006,10,United States Grand Prix,Ferrari,Felipe Massa,Michael Schumacher,25,61,2,1,8.0,10.0,0,0,1
2006,10,United States Grand Prix,Ferrari,Michael Schumacher,Felipe Massa,37,240,1,2,10.0,8.0,1,1,1
2006,10,United States Grand Prix,Honda,Jenson Button,Rubens Barrichello,26,109,,,,,,0,
2006,10,United States Grand Prix,Honda,Rubens Barrichello,Jenson Button,34,224,,,,,,1,
2006,10,United States Grand Prix,MF1,Christijan Albers,Tiago Monteiro,27,28,,,,,,1,
2006,10,United States Grand Prix,MF1,Tiago Monteiro,Christijan Albers,29,28,,,,,,0,
2006,10,United States Grand Prix,McLaren,Juan Pablo Montoya,Kimi Räikkönen,30,93,,,,,,0,
2006,10,United States Grand Prix,McLaren,Kimi Räikkönen,Juan Pablo Montoya,26,95,,,,,,1,
2006,10,United States Grand Prix,Red Bull,Christian Klien,David Coulthard,23,40,,,,,,1,
2006,10,United States Grand Prix,Red Bull,David Coulthard,Christian Klien,35,202,,,,,,0,
2006,10,United States Grand Prix,Renault,Fernando Alonso,Giancarlo Fisichella,24,78,5,3,4.0,6.0,0,0,0
2006,10,United States Grand Prix,Renault,Giancarlo Fisichella,Fernando Alonso,33,169,3,5,6.0,4.0,1,1,1
2006,10,United States Grand Prix,Super Aguri,Franck Montagny,Takuma Sato,28,5,,,,,,0,
2006,10,United States Grand Prix,Super Aguri,Takuma Sato,Franck Montagny,29,60,,,,,,1,
2006,10,United States Grand Prix,Toro Rosso,Scott Speed,Vitantonio Liuzzi,23,9,,,,,,1,
2006,10,United States Grand Prix,Toro Rosso,Vitantonio Liuzzi,Scott Speed,25,13,,,,,,0,
2006,10,United States Grand Prix,Toyota,Jarno Trulli,Ralf Schumacher,31,155,4,10,5.0,0.0,1,0,1
2006,10,United States Grand Prix,Toyota,Ralf Schumacher,Jarno Trulli,31,154,10,4,0.0,5.0,0,1,0
2006,10,United States Grand Prix,Williams,Mark Webber,Nico Rosberg,29,77,,,,,,1,
2006,10,United States Grand Prix,Williams,Nico Rosberg,Mark Webber,21,9,,,,,,0,
2006,11,French Grand Prix,BMW Sauber,Jacques Villeneuve,Nick Heidfeld,35,162,11,8,0.0,1.0,0,0,0
2006,11,French Grand Prix,BMW Sauber,Nick Heidfeld,Jacques Villeneuve,29,107,8,11,1.0,0.0,1,1,1
2006,11,French Grand Prix,Ferrari,Felipe Massa,Michael Schumacher,25,62,3,1,6.0,10.0,0,0,0
2006,11,French Grand Prix,Ferrari,Michael Schumacher,Felipe Massa,37,241,1,3,10.0,6.0,1,1,1
2006,11,French Grand Prix,Honda,Jenson Button,Rubens Barrichello,26,110,,,,,,0,
2006,11,French Grand Prix,Honda,Rubens Barrichello,Jenson Button,34,225,,,,,,1,
2006,11,French Grand Prix,MF1,Christijan Albers,Tiago Monteiro,27,29,,,,,,1,
2006,11,French Grand Prix,MF1,Tiago Monteiro,Christijan Albers,29,29,,,,,,0,
2006,11,French Grand Prix,McLaren,Kimi Räikkönen,Pedro de la Rosa,26,96,5,7,4.0,2.0,1,1,1
2006,11,French Grand Prix,McLaren,Pedro de la Rosa,Kimi Räikkönen,35,62,7,5,2.0,4.0,0,0,0
2006,11,French Grand Prix,Red Bull,Christian Klien,David Coulthard,23,41,12,9,0.0,0.0,0,0,0
2006,11,French Grand Prix,Red Bull,David Coulthard,Christian Klien,35,203,9,12,0.0,0.0,1,1,1
2006,11,French Grand Prix,Renault,Fernando Alonso,Giancarlo Fisichella,24,79,2,6,8.0,3.0,1,1,1
2006,11,French Grand Prix,Renault,Giancarlo Fisichella,Fernando Alonso,33,170,6,2,3.0,8.0,0,0,0
2006,11,French Grand Prix,Super Aguri,Franck Montagny,Takuma Sato,28,6,,,,,,1,
2006,11,French Grand Prix,Super Aguri,Takuma Sato,Franck Montagny,29,61,,,,,,0,
2006,11,French Grand Prix,Toro Rosso,Scott Speed,Vitantonio Liuzzi,23,10,10,13,0.0,0.0,1,1,1
2006,11,French Grand Prix,Toro Rosso,Vitantonio Liuzzi,Scott Speed,25,14,13,10,0.0,0.0,0,0,0
2006,11,French Grand Prix,Toyota,Jarno Trulli,Ralf Schumacher,32,156,,,,,,1,
2006,11,French Grand Prix,Toyota,Ralf Schumacher,Jarno Trulli,31,155,,,,,,0,
2006,11,French Grand Prix,Williams,Mark Webber,Nico Rosberg,29,78,,,,,,0,
2006,11,French Grand Prix,Williams,Nico Rosberg,Mark Webber,21,10,,,,,,1,
2006,12,German Grand Prix,BMW Sauber,Jacques Villeneuve,Nick Heidfeld,35,163,,,,,,1,
2006,12,German Grand Prix,BMW Sauber,Nick Heidfeld,Jacques Villeneuve,29,108,,,,,,0,
2006,12,German Grand Prix,Ferrari,Felipe Massa,Michael Schumacher,25,63,2,1,8.0,10.0,0,0,1
2006,12,German Grand Prix,Ferrari,Michael Schumacher,Felipe Massa,37,242,1,2,10.0,8.0,1,1,1
2006,12,German Grand Prix,Honda,Jenson Button,Rubens Barrichello,26,111,,,,,,1,
2006,12,German Grand Prix,Honda,Rubens Barrichello,Jenson Button,34,226,,,,,,0,
2006,12,German Grand Prix,MF1,Christijan Albers,Tiago Monteiro,27,30,,,,,,1,
2006,12,German Grand Prix,MF1,Tiago Monteiro,Christijan Albers,30,30,,,,,,0,
2006,12,German Grand Prix,McLaren,Kimi Räikkönen,Pedro de la Rosa,26,97,,,,,,1,
2006,12,German Grand Prix,McLaren,Pedro de la Rosa,Kimi Räikkönen,35,63,,,,,,0,
2006,12,German Grand Prix,Red Bull,Christian Klien,David Coulthard,23,42,8,11,1.0,0.0,1,0,1
2006,12,German Grand Prix,Red Bull,David Coulthard,Christian Klien,35,204,11,8,0.0,1.0,0,1,0
2006,12,German Grand Prix,Renault,Fernando Alonso,Giancarlo Fisichella,25,80,5,6,4.0,3.0,1,0,1
2006,12,German Grand Prix,Renault,Giancarlo Fisichella,Fernando Alonso,33,171,6,5,3.0,4.0,0,1,1
2006,12,German Grand Prix,Super Aguri,Sakon Yamamoto,Takuma Sato,24,0,,,,,,0,
2006,12,German Grand Prix,Super Aguri,Takuma Sato,Sakon Yamamoto,29,62,,,,,,1,
2006,12,German Grand Prix,Toro Rosso,Scott Speed,Vitantonio Liuzzi,23,11,12,10,0.0,0.0,0,,0
2006,12,German Grand Prix,Toro Rosso,Vitantonio Liuzzi,Scott Speed,25,15,10,12,0.0,0.0,1,,1
2006,12,German Grand Prix,Toyota,Jarno Trulli,Ralf Schumacher,32,157,7,9,2.0,0.0,1,0,1
2006,12,German Grand Prix,Toyota,Ralf Schumacher,Jarno Trulli,31,156,9,7,0.0,2.0,0,1,0
2006,12,German Grand Prix,Williams,Mark Webber,Nico Rosberg,29,79,,,,,,1,
2006,12,German Grand Prix,Williams,Nico Rosberg,Mark Webber,21,11,,,,,,0,
2006,13,Hungarian Grand Prix,BMW Sauber,Nick Heidfeld,Robert Kubica,29,109,,,,,,0,
2006,13,Hungarian Grand Prix,BMW Sauber,Robert Kubica,Nick Heidfeld,21,0,,,,,,1,
2006,13,Hungarian Grand Prix,Ferrari,Felipe Massa,Michael Schumacher,25,64,,,,,,1,
2006,13,Hungarian Grand Prix,Ferrari,Michael Schumacher,Felipe Massa,37,243,,,,,,0,
2006,13,Hungarian Grand Prix,Honda,Jenson Button,Rubens Barrichello,26,112,1,4,10.0,5.0,1,0,1
2006,13,Hungarian Grand Prix,Honda,Rubens Barrichello,Jenson Button,34,227,4,1,5.0,10.0,0,1,0
2006,13,Hungarian Grand Prix,MF1,Christijan Albers,Tiago Monteiro,27,31,10,9,0.0,0.0,0,0,1
2006,13,Hungarian Grand Prix,MF1,Tiago Monteiro,Christijan Albers,30,31,9,10,0.0,0.0,1,1,1
2006,13,Hungarian Grand Prix,McLaren,Kimi Räikkönen,Pedro de la Rosa,26,98,,,,,,1,
2006,13,Hungarian Grand Prix,McLaren,Pedro de la Rosa,Kimi Räikkönen,35,64,,,,,,0,
2006,13,Hungarian Grand Prix,Red Bull,Christian Klien,David Coulthard,23,43,,,,,,0,
2006,13,Hungarian Grand Prix,Red Bull,David Coulthard,Christian Klien,35,205,,,,,,1,
2006,13,Hungarian Grand Prix,Renault,Fernando Alonso,Giancarlo Fisichella,25,81,,,,,,0,
2006,13,Hungarian Grand Prix,Renault,Giancarlo Fisichella,Fernando Alonso,33,172,,,,,,1,
2006,13,Hungarian Grand Prix,Super Aguri,Sakon Yamamoto,Takuma Sato,24,1,,,,,,0,
2006,13,Hungarian Grand Prix,Super Aguri,Takuma Sato,Sakon Yamamoto,29,63,,,,,,1,
2006,13,Hungarian Grand Prix,Toro Rosso,Scott Speed,Vitantonio Liuzzi,23,12,,,,,,0,
2006,13,Hungarian Grand Prix,Toro Rosso,Vitantonio Liuzzi,Scott Speed,26,16,,,,,,1,
2006,13,Hungarian Grand Prix,Toyota,Jarno Trulli,Ralf Schumacher,32,158,,,,,,0,
2006,13,Hungarian Grand Prix,Toyota,Ralf Schumacher,Jarno Trulli,31,157,,,,,,1,
2006,13,Hungarian Grand Prix,Williams,Mark Webber,Nico Rosberg,29,80,,,,,,1,
2006,13,Hungarian Grand Prix,Williams,Nico Rosberg,Mark Webber,21,12,,,,,,0,
2006,14,Turkish Grand Prix,BMW Sauber,Nick Heidfeld,Robert Kubica,29,110,14,12,0.0,0.0,0,1,0
2006,14,Turkish Grand Prix,BMW Sauber,Robert Kubica,Nick Heidfeld,21,1,12,14,0.0,0.0,1,0,1
2006,14,Turkish Grand Prix,Ferrari,Felipe Massa,Michael Schumacher,25,65,1,3,10.0,6.0,1,1,1
2006,14,Turkish Grand Prix,Ferrari,Michael Schumacher,Felipe Massa,37,244,3,1,6.0,10.0,0,0,0
2006,14,Turkish Grand Prix,Honda,Jenson Button,Rubens Barrichello,26,113,4,8,5.0,1.0,1,1,1
2006,14,Turkish Grand Prix,Honda,Rubens Barrichello,Jenson Button,34,228,8,4,1.0,5.0,0,0,0
2006,14,Turkish Grand Prix,MF1,Christijan Albers,Tiago Monteiro,27,32,,,,,,1,
2006,14,Turkish Grand Prix,MF1,Tiago Monteiro,Christijan Albers,30,32,,,,,,0,
2006,14,Turkish Grand Prix,McLaren,Kimi Räikkönen,Pedro de la Rosa,26,99,,,,,,1,
2006,14,Turkish Grand Prix,McLaren,Pedro de la Rosa,Kimi Räikkönen,35,65,,,,,,0,
2006,14,Turkish Grand Prix,Red Bull,Christian Klien,David Coulthard,23,44,,,,,,1,
2006,14,Turkish Grand Prix,Red Bull,David Coulthard,Christian Klien,35,206,,,,,,0,
2006,14,Turkish Grand Prix,Renault,Fernando Alonso,Giancarlo Fisichella,25,82,2,6,8.0,3.0,1,1,1
2006,14,Turkish Grand Prix,Renault,Giancarlo Fisichella,Fernando Alonso,33,173,6,2,3.0,8.0,0,0,0
2006,14,Turkish Grand Prix,Super Aguri,Sakon Yamamoto,Takuma Sato,24,2,,,,,,1,
2006,14,Turkish Grand Prix,Super Aguri,Takuma Sato,Sakon Yamamoto,29,64,,,,,,0,
2006,14,Turkish Grand Prix,Toro Rosso,Scott Speed,Vitantonio Liuzzi,23,13,,,,,,1,
2006,14,Turkish Grand Prix,Toro Rosso,Vitantonio Liuzzi,Scott Speed,26,17,,,,,,0,
2006,14,Turkish Grand Prix,Toyota,Jarno Trulli,Ralf Schumacher,32,159,9,7,0.0,2.0,0,0,0
2006,14,Turkish Grand Prix,Toyota,Ralf Schumacher,Jarno Trulli,31,158,7,9,2.0,0.0,1,1,1
2006,14,Turkish Grand Prix,Williams,Mark Webber,Nico Rosberg,30,81,,,,,,1,
2006,14,Turkish Grand Prix,Williams,Nico Rosberg,Mark Webber,21,13,,,,,,0,
2006,15,Italian Grand Prix,BMW Sauber,Nick Heidfeld,Robert Kubica,29,111,8,3,1.0,6.0,0,1,0
2006,15,Italian Grand Prix,BMW Sauber,Robert Kubica,Nick Heidfeld,21,2,3,8,6.0,1.0,1,0,1
2006,15,Italian Grand Prix,Ferrari,Felipe Massa,Michael Schumacher,25,66,9,1,0.0,10.0,0,0,0
2006,15,Italian Grand Prix,Ferrari,Michael Schumacher,Felipe Massa,37,245,1,9,10.0,0.0,1,1,1
2006,15,Italian Grand Prix,Honda,Jenson Button,Rubens Barrichello,26,114,5,6,4.0,3.0,1,1,1
2006,15,Italian Grand Prix,Honda,Rubens Barrichello,Jenson Button,34,229,6,5,3.0,4.0,0,0,1
2006,15,Italian Grand Prix,McLaren,Kimi Räikkönen,Pedro de la Rosa,26,100,,,,,,1,
2006,15,Italian Grand Prix,McLaren,Pedro de la Rosa,Kimi Räikkönen,35,66,,,,,,0,
2006,15,Italian Grand Prix,Red Bull,Christian Klien,David Coulthard,23,45,11,12,0.0,0.0,1,0,1
2006,15,Italian Grand Prix,Red Bull,David Coulthard,Christian Klien,35,207,12,11,0.0,0.0,0,1,1
2006,15,Italian Grand Prix,Renault,Fernando Alonso,Giancarlo Fisichella,25,83,,,,,,0,
2006,15,Italian Grand Prix,Renault,Giancarlo Fisichella,Fernando Alonso,33,174,,,,,,1,
2006,15,Italian Grand Prix,Spyker MF1,Christijan Albers,Tiago Monteiro,27,33,,,,,,1,
2006,15,Italian Grand Prix,Spyker MF1,Tiago Monteiro,Christijan Albers,30,33,,,,,,0,
2006,15,Italian Grand Prix,Super Aguri,Sakon Yamamoto,Takuma Sato,24,3,,,,,,0,
2006,15,Italian Grand Prix,Super Aguri,Takuma Sato,Sakon Yamamoto,29,65,,,,,,1,
2006,15,Italian Grand Prix,Toro Rosso,Scott Speed,Vitantonio Liuzzi,23,14,13,14,0.0,0.0,1,1,1
2006,15,Italian Grand Prix,Toro Rosso,Vitantonio Liuzzi,Scott Speed,26,18,14,13,0.0,0.0,0,0,1
2006,15,Italian Grand Prix,Toyota,Jarno Trulli,Ralf Schumacher,32,160,7,15,2.0,0.0,1,1,1
2006,15,Italian Grand Prix,Toyota,Ralf Schumacher,Jarno Trulli,31,159,15,7,0.0,2.0,0,0,0
2006,15,Italian Grand Prix,Williams,Mark Webber,Nico Rosberg,30,82,,,,,,0,
2006,15,Italian Grand Prix,Williams,Nico Rosberg,Mark Webber,21,14,,,,,,1,
2006,16,Chinese Grand Prix,BMW Sauber,Nick Heidfeld,Robert Kubica,29,112,7,13,2.0,0.0,1,1,1
2006,16,Chinese Grand Prix,BMW Sauber,Robert Kubica,Nick Heidfeld,21,3,13,7,0.0,2.0,0,0,0
2006,16,Chinese Grand Prix,Ferrari,Felipe Massa,Michael Schumacher,25,67,,,,,,0,
2006,16,Chinese Grand Prix,Ferrari,Michael Schumacher,Felipe Massa,37,246,,,,,,1,
2006,16,Chinese Grand Prix,Honda,Jenson Button,Rubens Barrichello,26,115,4,6,5.0,3.0,1,0,1
2006,16,Chinese Grand Prix,Honda,Rubens Barrichello,Jenson Button,34,230,6,4,3.0,5.0,0,1,0
2006,16,Chinese Grand Prix,McLaren,Kimi Räikkönen,Pedro de la Rosa,26,101,,,,,,1,
2006,16,Chinese Grand Prix,McLaren,Pedro de la Rosa,Kimi Räikkönen,35,67,,,,,,0,
2006,16,Chinese Grand Prix,Red Bull,David Coulthard,Robert Doornbos,35,208,9,12,0.0,0.0,1,0,1
2006,16,Chinese Grand Prix,Red Bull,Robert Doornbos,David Coulthard,25,8,12,9,0.0,0.0,0,1,0
2006,16,Chinese Grand Prix,Renault,Fernando Alonso,Giancarlo Fisichella,25,84,2,3,8.0,6.0,1,1,1
2006,16,Chinese Grand Prix,Renault,Giancarlo Fisichella,Fernando Alonso,33,175,3,2,6.0,8.0,0,0,1
2006,16,Chinese Grand Prix,Spyker MF1,Christijan Albers,Tiago Monteiro,27,34,,,,,,0,
2006,16,Chinese Grand Prix,Spyker MF1,Tiago Monteiro,Christijan Albers,30,34,,,,,,1,
2006,16,Chinese Grand Prix,Super Aguri,Sakon Yamamoto,Takuma Sato,24,4,,,,,,1,
2006,16,Chinese Grand Prix,Super Aguri,Takuma Sato,Sakon Yamamoto,29,66,,,,,,0,
2006,16,Chinese Grand Prix,Toro Rosso,Scott Speed,Vitantonio Liuzzi,23,15,14,10,0.0,0.0,0,1,0
2006,16,Chinese Grand Prix,Toro Rosso,Vitantonio Liuzzi,Scott Speed,26,19,10,14,0.0,0.0,1,0,1
2006,16,Chinese Grand Prix,Toyota,Jarno Trulli,Ralf Schumacher,32,161,,,,,,0,
2006,16,Chinese Grand Prix,Toyota,Ralf Schumacher,Jarno Trulli,31,160,,,,,,1,
2006,16,Chinese Grand Prix,Williams,Mark Webber,Nico Rosberg,30,83,8,11,1.0,0.0,1,1,1
2006,16,Chinese Grand Prix,Williams,Nico Rosberg,Mark Webber,21,15,11,8,0.0,1.0,0,0,0
2006,17,Japanese Grand Prix,BMW Sauber,Nick Heidfeld,Robert Kubica,29,113,8,9,1.0,0.0,1,1,1
2006,17,Japanese Grand Prix,BMW Sauber,Robert Kubica,Nick Heidfeld,21,4,9,8,0.0,1.0,0,0,1
2006,17,Japanese Grand Prix,Ferrari,Felipe Massa,Michael Schumacher,25,68,,,,,,1,
2006,17,Japanese Grand Prix,Ferrari,Michael Schumacher,Felipe Massa,37,247,,,,,,0,
2006,17,Japanese Grand Prix,Honda,Jenson Button,Rubens Barrichello,26,116,4,12,5.0,0.0,1,1,1
2006,17,Japanese Grand Prix,Honda,Rubens Barrichello,Jenson Button,34,231,12,4,0.0,5.0,0,0,0
2006,17,Japanese Grand Prix,McLaren,Kimi Räikkönen,Pedro de la Rosa,26,102,5,11,4.0,0.0,1,1,1
2006,17,Japanese Grand Prix,McLaren,Pedro de la Rosa,Kimi Räikkönen,35,68,11,5,0.0,4.0,0,0,0
2006,17,Japanese Grand Prix,Red Bull,David Coulthard,Robert Doornbos,35,209,,,,,,1,
2006,17,Japanese Grand Prix,Red Bull,Robert Doornbos,David Coulthard,25,9,,,,,,0,
2006,17,Japanese Grand Prix,Renault,Fernando Alonso,Giancarlo Fisichella,25,85,1,3,10.0,6.0,1,1,1
2006,17,Japanese Grand Prix,Renault,Giancarlo Fisichella,Fernando Alonso,33,176,3,1,6.0,10.0,0,0,0
2006,17,Japanese Grand Prix,Spyker MF1,Christijan Albers,Tiago Monteiro,27,35,,,,,,1,
2006,17,Japanese Grand Prix,Spyker MF1,Tiago Monteiro,Christijan Albers,30,35,,,,,,0,
2006,17,Japanese Grand Prix,Super Aguri,Sakon Yamamoto,Takuma Sato,24,5,17,15,0.0,0.0,0,,0
2006,17,Japanese Grand Prix,Super Aguri,Takuma Sato,Sakon Yamamoto,29,67,15,17,0.0,0.0,1,,1
2006,17,Japanese Grand Prix,Toro Rosso,Scott Speed,Vitantonio Liuzzi,23,16,,,,,,0,
2006,17,Japanese Grand Prix,Toro Rosso,Vitantonio Liuzzi,Scott Speed,26,20,,,,,,1,
2006,17,Japanese Grand Prix,Toyota,Jarno Trulli,Ralf Schumacher,32,162,6,7,3.0,2.0,1,0,1
2006,17,Japanese Grand Prix,Toyota,Ralf Schumacher,Jarno Trulli,31,161,7,6,2.0,3.0,0,1,1
2006,17,Japanese Grand Prix,Williams,Mark Webber,Nico Rosberg,30,84,,,,,,0,
2006,17,Japanese Grand Prix,Williams,Nico Rosberg,Mark Webber,21,16,,,,,,1,
2006,18,Brazilian Grand Prix,BMW Sauber,Nick Heidfeld,Robert Kubica,29,114,,,,,,1,
2006,18,Brazilian Grand Prix,BMW Sauber,Robert Kubica,Nick Heidfeld,21,5,,,,,,0,
2006,18,Brazilian Grand Prix,Ferrari,Felipe Massa,Michael Schumacher,25,69,1,4,10.0,5.0,1,1,1
2006,18,Brazilian Grand Prix,Ferrari,Michael Schumacher,Felipe Massa,37,248,4,1,5.0,10.0,0,0,0
2006,18,Brazilian Grand Prix,Honda,Jenson Button,Rubens Barrichello,26,117,3,7,6.0,2.0,1,0,1
2006,18,Brazilian Grand Prix,Honda,Rubens Barrichello,Jenson Button,34,232,7,3,2.0,6.0,0,1,0
2006,18,Brazilian Grand Prix,McLaren,Kimi Räikkönen,Pedro de la Rosa,27,103,5,8,4.0,1.0,1,1,1
2006,18,Brazilian Grand Prix,McLaren,Pedro de la Rosa,Kimi Räikkönen,35,69,8,5,1.0,4.0,0,0,0
2006,18,Brazilian Grand Prix,Red Bull,David Coulthard,Robert Doornbos,35,210,,,,,,0,
2006,18,Brazilian Grand Prix,Red Bull,Robert Doornbos,David Coulthard,25,10,,,,,,1,
2006,18,Brazilian Grand Prix,Renault,Fernando Alonso,Giancarlo Fisichella,25,86,2,6,8.0,3.0,1,1,1
2006,18,Brazilian Grand Prix,Renault,Giancarlo Fisichella,Fernando Alonso,33,177,6,2,3.0,8.0,0,0,0
2006,18,Brazilian Grand Prix,Spyker MF1,Christijan Albers,Tiago Monteiro,27,36,14,15,0.0,0.0,1,,1
2006,18,Brazilian Grand Prix,Spyker MF1,Tiago Monteiro,Christijan Albers,30,36,15,14,0.0,0.0,0,,1
2006,18,Brazilian Grand Prix,Super Aguri,Sakon Yamamoto,Takuma Sato,24,6,16,10,0.0,0.0,0,0,0
2006,18,Brazilian Grand Prix,Super Aguri,Takuma Sato,Sakon Yamamoto,29,68,10,16,0.0,0.0,1,1,1
2006,18,Brazilian Grand Prix,Toro Rosso,Scott Speed,Vitantonio Liuzzi,23,17,11,13,0.0,0.0,1,0,1
2006,18,Brazilian Grand Prix,Toro Rosso,Vitantonio Liuzzi,Scott Speed,26,21,13,11,0.0,0.0,0,1,0
2006,18,Brazilian Grand Prix,Toyota,Jarno Trulli,Ralf Schumacher,32,163,,,,,,1,
2006,18,Brazilian Grand Prix,Toyota,Ralf Schumacher,Jarno Trulli,31,162,,,,,,0,
2006,18,Brazilian Grand Prix,Williams,Mark Webber,Nico Rosberg,30,85,,,,,,1,
2006,18,Brazilian Grand Prix,Williams,Nico Rosberg,Mark Webber,21,17,,,,,,0,
2007,1,Australian Grand Prix,BMW Sauber,Nick Heidfeld,Robert Kubica,29,115,,,,,,1,
2007,1,Australian Grand Prix,BMW Sauber,Robert Kubica,Nick Heidfeld,22,6,,,,,,0,
2007,1,Australian Grand Prix,Ferrari,Felipe Massa,Kimi Räikkönen,25,70,6,1,3.0,10.0,0,0,0
2007,1,Australian Grand Prix,Ferrari,Kimi Räikkönen,Felipe Massa,27,104,1,6,10.0,3.0,1,1,1
2007,1,Australian Grand Prix,Honda,Jenson Button,Rubens Barrichello,27,118,15,11,0.0,0.0,0,1,0
2007,1,Australian Grand Prix,Honda,Rubens Barrichello,Jenson Button,34,233,11,15,0.0,0.0,1,0,1
2007,1,Australian Grand Prix,McLaren,Fernando Alonso,Lewis Hamilton,25,87,2,3,8.0,6.0,1,1,1
2007,1,Australian Grand Prix,McLaren,Lewis Hamilton,Fernando Alonso,22,0,3,2,6.0,8.0,0,0,1
2007,1,Australian Grand Prix,Red Bull,David Coulthard,Mark Webber,35,211,,,,,,0,
2007,1,Australian Grand Prix,Red Bull,Mark Webber,David Coulthard,30,86,,,,,,1,
2007,1,Australian Grand Prix,Renault,Giancarlo Fisichella,Heikki Kovalainen,34,178,5,10,4.0,0.0,1,1,1
2007,1,Australian Grand Prix,Renault,Heikki Kovalainen,Giancarlo Fisichella,25,0,10,5,0.0,4.0,0,0,0
2007,1,Australian Grand Prix,Spyker,Adrian Sutil,Christijan Albers,24,0,,,,,,1,
2007,1,Australian Grand Prix,Spyker,Christijan Albers,Adrian Sutil,27,37,,,,,,0,
2007,1,Australian Grand Prix,Super Aguri,Anthony Davidson,Takuma Sato,27,3,16,12,0.0,0.0,0,0,0
2007,1,Australian Grand Prix,Super Aguri,Takuma Sato,Anthony Davidson,30,69,12,16,0.0,0.0,1,1,1
2007,1,Australian Grand Prix,Toro Rosso,Scott Speed,Vitantonio Liuzzi,24,18,,,,,,1,
2007,1,Australian Grand Prix,Toro Rosso,Vitantonio Liuzzi,Scott Speed,26,22,,,,,,0,
2007,1,Australian Grand Prix,Toyota,Jarno Trulli,Ralf Schumacher,32,164,9,8,0.0,1.0,0,1,1
2007,1,Australian Grand Prix,Toyota,Ralf Schumacher,Jarno Trulli,31,163,8,9,1.0,0.0,1,0,1
2007,1,Australian Grand Prix,Williams,Alexander Wurz,Nico Rosberg,33,53,,,,,,0,
2007,1,Australian Grand Prix,Williams,Nico Rosberg,Alexander Wurz,21,18,,,,,,1,
2007,2,Malaysian Grand Prix,BMW Sauber,Nick Heidfeld,Robert Kubica,29,116,4,18,5.0,0.0,1,1,1
2007,2,Malaysian Grand Prix,BMW Sauber,Robert Kubica,Nick Heidfeld,22,7,18,4,0.0,5.0,0,0,0
2007,2,Malaysian Grand Prix,Ferrari,Felipe Massa,Kimi Räikkönen,25,71,5,3,4.0,6.0,0,1,0
2007,2,Malaysian Grand Prix,Ferrari,Kimi Räikkönen,Felipe Massa,27,105,3,5,6.0,4.0,1,0,1
2007,2,Malaysian Grand Prix,Honda,Jenson Button,Rubens Barrichello,27,119,12,11,0.0,0.0,0,1,1
2007,2,Malaysian Grand Prix,Honda,Rubens Barrichello,Jenson Button,34,234,11,12,0.0,0.0,1,0,1
2007,2,Malaysian Grand Prix,McLaren,Fernando Alonso,Lewis Hamilton,25,88,1,2,10.0,8.0,1,1,1
2007,2,Malaysian Grand Prix,McLaren,Lewis Hamilton,Fernando Alonso,22,1,2,1,8.0,10.0,0,0,1
2007,2,Malaysian Grand Prix,Red Bull,David Coulthard,Mark Webber,36,212,,,,,,0,
2007,2,Malaysian Grand Prix,Red Bull,Mark Webber,David Coulthard,30,87,,,,,,1,
2007,2,Malaysian Grand Prix,Renault,Giancarlo Fisichella,Heikki Kovalainen,34,179,6,8,3.0,1.0,1,0,1
2007,2,Malaysian Grand Prix,Renault,Heikki Kovalainen,Giancarlo Fisichella,25,1,8,6,1.0,3.0,0,1,0
2007,2,Malaysian Grand Prix,Spyker,Adrian Sutil,Christijan Albers,24,1,,,,,,0,
2007,2,Malaysian Grand Prix,Spyker,Christijan Albers,Adrian Sutil,27,38,,,,,,1,
2007,2,Malaysian Grand Prix,Super Aguri,Anthony Davidson,Takuma Sato,27,4,16,13,0.0,0.0,0,0,0
2007,2,Malaysian Grand Prix,Super Aguri,Takuma Sato,Anthony Davidson,30,70,13,16,0.0,0.0,1,1,1
2007,2,Malaysian Grand Prix,Toro Rosso,Scott Speed,Vitantonio Liuzzi,24,19,14,17,0.0,0.0,1,0,1
2007,2,Malaysian Grand Prix,Toro Rosso,Vitantonio Liuzzi,Scott Speed,26,23,17,14,0.0,0.0,0,1,0
2007,2,Malaysian Grand Prix,Toyota,Jarno Trulli,Ralf Schumacher,32,165,7,15,2.0,0.0,1,1,1
2007,2,Malaysian Grand Prix,Toyota,Ralf Schumacher,Jarno Trulli,31,164,15,7,0.0,2.0,0,0,0
2007,2,Malaysian Grand Prix,Williams,Alexander Wurz,Nico Rosberg,33,54,,,,,,0,
2007,2,Malaysian Grand Prix,Williams,Nico Rosberg,Alexander Wurz,21,19,,,,,,1,
2007,3,Bahrain Grand Prix,BMW Sauber,Nick Heidfeld,Robert Kubica,29,117,4,6,5.0,3.0,1,1,1
2007,3,Bahrain Grand Prix,BMW Sauber,Robert Kubica,Nick Heidfeld,22,8,6,4,3.0,5.0,0,0,0
2007,3,Bahrain Grand Prix,Ferrari,Felipe Massa,Kimi Räikkönen,25,72,1,3,10.0,6.0,1,1,1
2007,3,Bahrain Grand Prix,Ferrari,Kimi Räikkönen,Felipe Massa,27,106,3,1,6.0,10.0,0,0,0
2007,3,Bahrain Grand Prix,Honda,Jenson Button,Rubens Barrichello,27,120,,,,,,0,
2007,3,Bahrain Grand Prix,Honda,Rubens Barrichello,Jenson Button,34,235,,,,,,1,
2007,3,Bahrain Grand Prix,McLaren,Fernando Alonso,Lewis Hamilton,25,89,5,2,4.0,8.0,0,0,0
2007,3,Bahrain Grand Prix,McLaren,Lewis Hamilton,Fernando Alonso,22,2,2,5,8.0,4.0,1,1,1
2007,3,Bahrain Grand Prix,Red Bull,David Coulthard,Mark Webber,36,213,,,,,,0,
2007,3,Bahrain Grand Prix,Red Bull,Mark Webber,David Coulthard,30,88,,,,,,1,
2007,3,Bahrain Grand Prix,Renault,Giancarlo Fisichella,Heikki Kovalainen,34,180,8,9,1.0,0.0,1,1,1
2007,3,Bahrain Grand Prix,Renault,Heikki Kovalainen,Giancarlo Fisichella,25,2,9,8,0.0,1.0,0,0,1
2007,3,Bahrain Grand Prix,Spyker,Adrian Sutil,Christijan Albers,24,2,15,14,0.0,0.0,0,1,1
2007,3,Bahrain Grand Prix,Spyker,Christijan Albers,Adrian Sutil,27,39,14,15,0.0,0.0,1,0,1
2007,3,Bahrain Grand Prix,Super Aguri,Anthony Davidson,Takuma Sato,27,5,,,,,,1,
2007,3,Bahrain Grand Prix,Super Aguri,Takuma Sato,Anthony Davidson,30,71,,,,,,0,
2007,3,Bahrain Grand Prix,Toro Rosso,Scott Speed,Vitantonio Liuzzi,24,20,,,,,,0,
2007,3,Bahrain Grand Prix,Toro Rosso,Vitantonio Liuzzi,Scott Speed,26,24,,,,,,1,
2007,3,Bahrain Grand Prix,Toyota,Jarno Trulli,Ralf Schumacher,32,166,7,12,2.0,0.0,1,1,1
2007,3,Bahrain Grand Prix,Toyota,Ralf Schumacher,Jarno Trulli,31,165,12,7,0.0,2.0,0,0,0
2007,3,Bahrain Grand Prix,Williams,Alexander Wurz,Nico Rosberg,33,55,11,10,0.0,0.0,0,0,1
2007,3,Bahrain Grand Prix,Williams,Nico Rosberg,Alexander Wurz,21,20,10,11,0.0,0.0,1,1,1
2007,4,Spanish Grand Prix,BMW Sauber,Nick Heidfeld,Robert Kubica,30,118,,,,,,0,
2007,4,Spanish Grand Prix,BMW Sauber,Robert Kubica,Nick Heidfeld,22,9,,,,,,1,
2007,4,Spanish Grand Prix,Ferrari,Felipe Massa,Kimi Räikkönen,26,73,,,,,,1,
2007,4,Spanish Grand Prix,Ferrari,Kimi Räikkönen,Felipe Massa,27,107,,,,,,0,
2007,4,Spanish Grand Prix,Honda,Jenson Button,Rubens Barrichello,27,121,12,10,0.0,0.0,0,0,0
2007,4,Spanish Grand Prix,Honda,Rubens Barrichello,Jenson Button,34,236,10,12,0.0,0.0,1,1,1
2007,4,Spanish Grand Prix,McLaren,Fernando Alonso,Lewis Hamilton,25,90,3,2,6.0,8.0,0,1,1
2007,4,Spanish Grand Prix,McLaren,Lewis Hamilton,Fernando Alonso,22,3,2,3,8.0,6.0,1,0,1
2007,4,Spanish Grand Prix,Red Bull,David Coulthard,Mark Webber,36,214,,,,,,1,
2007,4,Spanish Grand Prix,Red Bull,Mark Webber,David Coulthard,30,89,,,,,,0,
2007,4,Spanish Grand Prix,Renault,Giancarlo Fisichella,Heikki Kovalainen,34,181,9,7,0.0,2.0,0,0,0
2007,4,Spanish Grand Prix,Renault,Heikki Kovalainen,Giancarlo Fisichella,25,3,7,9,2.0,0.0,1,1,1
2007,4,Spanish Grand Prix,Spyker,Adrian Sutil,Christijan Albers,24,3,13,14,0.0,0.0,1,1,1
2007,4,Spanish Grand Prix,Spyker,Christijan Albers,Adrian Sutil,28,40,14,13,0.0,0.0,0,0,1
2007,4,Spanish Grand Prix,Super Aguri,Anthony Davidson,Takuma Sato,28,6,11,8,0.0,1.0,0,0,0
2007,4,Spanish Grand Prix,Super Aguri,Takuma Sato,Anthony Davidson,30,72,8,11,1.0,0.0,1,1,1
2007,4,Spanish Grand Prix,Toyota,Jarno Trulli,Ralf Schumacher,32,167,,,,,,1,
2007,4,Spanish Grand Prix,Toyota,Ralf Schumacher,Jarno Trulli,31,166,,,,,,0,
2007,4,Spanish Grand Prix,Williams,Alexander Wurz,Nico Rosberg,33,56,,,,,,0,
2007,4,Spanish Grand Prix,Williams,Nico Rosberg,Alexander Wurz,21,21,,,,,,1,
2007,5,Monaco Grand Prix,BMW Sauber,Nick Heidfeld,Robert Kubica,30,119,6,5,3.0,4.0,0,1,1
2007,5,Monaco Grand Prix,BMW Sauber,Robert Kubica,Nick Heidfeld,22,10,5,6,4.0,3.0,1,0,1
2007,5,Monaco Grand Prix,Ferrari,Felipe Massa,Kimi Räikkönen,26,74,3,8,6.0,1.0,1,1,1
2007,5,Monaco Grand Prix,Ferrari,Kimi Räikkönen,Felipe Massa,27,108,8,3,1.0,6.0,0,0,0
2007,5,Monaco Grand Prix,Honda,Jenson Button,Rubens Barrichello,27,122,11,10,0.0,0.0,0,0,1
2007,5,Monaco Grand Prix,Honda,Rubens Barrichello,Jenson Button,35,237,10,11,0.0,0.0,1,1,1
2007,5,Monaco Grand Prix,McLaren,Fernando Alonso,Lewis Hamilton,25,91,1,2,10.0,8.0,1,1,1
2007,5,Monaco Grand Prix,McLaren,Lewis Hamilton,Fernando Alonso,22,4,2,1,8.0,10.0,0,0,1
2007,5,Monaco Grand Prix,Red Bull,David Coulthard,Mark Webber,36,215,,,,,,0,
2007,5,Monaco Grand Prix,Red Bull,Mark Webber,David Coulthard,30,90,,,,,,1,
2007,5,Monaco Grand Prix,Renault,Giancarlo Fisichella,Heikki Kovalainen,34,182,,,,,,1,
2007,5,Monaco Grand Prix,Renault,Heikki Kovalainen,Giancarlo Fisichella,25,4,,,,,,0,
2007,5,Monaco Grand Prix,Super Aguri,Anthony Davidson,Takuma Sato,28,7,18,17,0.0,0.0,0,1,1
2007,5,Monaco Grand Prix,Super Aguri,Takuma Sato,Anthony Davidson,30,73,17,18,0.0,0.0,1,0,1
2007,5,Monaco Grand Prix,Toro Rosso,Scott Speed,Vitantonio Liuzzi,24,22,,,,,,0,
2007,5,Monaco Grand Prix,Toro Rosso,Vitantonio Liuzzi,Scott Speed,26,26,,,,,,1,
2007,5,Monaco Grand Prix,Toyota,Jarno Trulli,Ralf Schumacher,32,168,15,16,0.0,0.0,1,1,1
2007,5,Monaco Grand Prix,Toyota,Ralf Schumacher,Jarno Trulli,31,167,16,15,0.0,0.0,0,0,1
2007,5,Monaco Grand Prix,Williams,Alexander Wurz,Nico Rosberg,33,57,7,12,2.0,0.0,1,0,1
2007,5,Monaco Grand Prix,Williams,Nico Rosberg,Alexander Wurz,21,22,12,7,0.0,2.0,0,1,0
2007,6,Canadian Grand Prix,BMW Sauber,Nick Heidfeld,Robert Kubica,30,120,,,,,,1,
2007,6,Canadian Grand Prix,BMW Sauber,Robert Kubica,Nick Heidfeld,22,11,,,,,,0,
2007,6,Canadian Grand Prix,Ferrari,Felipe Massa,Kimi Räikkönen,26,75,,,,,,0,
2007,6,Canadian Grand Prix,Ferrari,Kimi Räikkönen,Felipe Massa,27,109,,,,,,1,
2007,6,Canadian Grand Prix,Honda,Jenson Button,Rubens Barrichello,27,123,,,,,,0,
2007,6,Canadian Grand Prix,Honda,Rubens Barrichello,Jenson Button,35,238,,,,,,1,
2007,6,Canadian Grand Prix,McLaren,Fernando Alonso,Lewis Hamilton,25,92,7,1,2.0,10.0,0,0,0
2007,6,Canadian Grand Prix,McLaren,Lewis Hamilton,Fernando Alonso,22,5,1,7,10.0,2.0,1,1,1
2007,6,Canadian Grand Prix,Red Bull,David Coulthard,Mark Webber,36,216,,,,,,0,
2007,6,Canadian Grand Prix,Red Bull,Mark Webber,David Coulthard,30,91,,,,,,1,
2007,6,Canadian Grand Prix,Renault,Giancarlo Fisichella,Heikki Kovalainen,34,183,,,,,,1,
2007,6,Canadian Grand Prix,Renault,Heikki Kovalainen,Giancarlo Fisichella,25,5,,,,,,0,
2007,6,Canadian Grand Prix,Spyker,Adrian Sutil,Christijan Albers,24,5,,,,,,1,
2007,6,Canadian Grand Prix,Spyker,Christijan Albers,Adrian Sutil,28,42,,,,,,0,
2007,6,Canadian Grand Prix,Super Aguri,Anthony Davidson,Takuma Sato,28,8,11,6,0.0,3.0,0,0,0
2007,6,Canadian Grand Prix,Super Aguri,Takuma Sato,Anthony Davidson,30,74,6,11,3.0,0.0,1,1,1
2007,6,Canadian Grand Prix,Toro Rosso,Scott Speed,Vitantonio Liuzzi,24,23,,,,,,0,
2007,6,Canadian Grand Prix,Toro Rosso,Vitantonio Liuzzi,Scott Speed,26,27,,,,,,1,
2007,6,Canadian Grand Prix,Toyota,Jarno Trulli,Ralf Schumacher,32,169,,,,,,1,
2007,6,Canadian Grand Prix,Toyota,Ralf Schumacher,Jarno Trulli,31,168,,,,,,0,
2007,6,Canadian Grand Prix,Williams,Alexander Wurz,Nico Rosberg,33,58,3,10,6.0,0.0,1,0,1
2007,6,Canadian Grand Prix,Williams,Nico Rosberg,Alexander Wurz,21,23,10,3,0.0,6.0,0,1,0
2007,7,United States Grand Prix,BMW Sauber,Nick Heidfeld,Sebastian Vettel,30,121,,,,,,1,
2007,7,United States Grand Prix,BMW Sauber,Sebastian Vettel,Nick Heidfeld,19,0,,,,,,0,
2007,7,United States Grand Prix,Ferrari,Felipe Massa,Kimi Räikkönen,26,76,3,4,6.0,5.0,1,1,1
2007,7,United States Grand Prix,Ferrari,Kimi Räikkönen,Felipe Massa,27,110,4,3,5.0,6.0,0,0,1
2007,7,United States Grand Prix,Honda,Jenson Button,Rubens Barrichello,27,124,,,,,,1,
2007,7,United States Grand Prix,Honda,Rubens Barrichello,Jenson Button,35,239,,,,,,0,
2007,7,United States Grand Prix,McLaren,Fernando Alonso,Lewis Hamilton,25,93,2,1,8.0,10.0,0,0,1
2007,7,United States Grand Prix,McLaren,Lewis Hamilton,Fernando Alonso,22,6,1,2,10.0,8.0,1,1,1
2007,7,United States Grand Prix,Red Bull,David Coulthard,Mark Webber,36,217,,,,,,0,
2007,7,United States Grand Prix,Red Bull,Mark Webber,David Coulthard,30,92,,,,,,1,
2007,7,United States Grand Prix,Renault,Giancarlo Fisichella,Heikki Kovalainen,34,184,9,5,0.0,4.0,0,0,0
2007,7,United States Grand Prix,Renault,Heikki Kovalainen,Giancarlo Fisichella,25,6,5,9,4.0,0.0,1,1,1
2007,7,United States Grand Prix,Spyker,Adrian Sutil,Christijan Albers,24,6,14,15,0.0,0.0,1,1,1
2007,7,United States Grand Prix,Spyker,Christijan Albers,Adrian Sutil,28,43,15,14,0.0,0.0,0,0,1
2007,7,United States Grand Prix,Super Aguri,Anthony Davidson,Takuma Sato,28,9,,,,,,1,
2007,7,United States Grand Prix,Super Aguri,Takuma Sato,Anthony Davidson,30,75,,,,,,0,
2007,7,United States Grand Prix,Toro Rosso,Scott Speed,Vitantonio Liuzzi,24,24,,,,,,0,
2007,7,United States Grand Prix,Toro Rosso,Vitantonio Liuzzi,Scott Speed,26,28,,,,,,1,
2007,7,United States Grand Prix,Toyota,Jarno Trulli,Ralf Schumacher,32,170,,,,,,1,
2007,7,United States Grand Prix,Toyota,Ralf Schumacher,Jarno Trulli,31,169,,,,,,0,
2007,7,United States Grand Prix,Williams,Alexander Wurz,Nico Rosberg,33,59,,,,,,0,
2007,7,United States Grand Prix,Williams,Nico Rosberg,Alexander Wurz,21,24,,,,,,1,
2007,8,French Grand Prix,BMW Sauber,Nick Heidfeld,Robert Kubica,30,122,5,4,4.0,5.0,0,0,1
2007,8,French Grand Prix,BMW Sauber,Robert Kubica,Nick Heidfeld,22,12,4,5,5.0,4.0,1,1,1
2007,8,French Grand Prix,Ferrari,Felipe Massa,Kimi Räikkönen,26,77,2,1,8.0,10.0,0,1,1
2007,8,French Grand Prix,Ferrari,Kimi Räikkönen,Felipe Massa,27,111,1,2,10.0,8.0,1,0,1
2007,8,French Grand Prix,Honda,Jenson Button,Rubens Barrichello,27,125,8,11,1.0,0.0,1,1,1
2007,8,French Grand Prix,Honda,Rubens Barrichello,Jenson Button,35,240,11,8,0.0,1.0,0,0,0
2007,8,French Grand Prix,McLaren,Fernando Alonso,Lewis Hamilton,25,94,7,3,2.0,6.0,0,0,0
2007,8,French Grand Prix,McLaren,Lewis Hamilton,Fernando Alonso,22,7,3,7,6.0,2.0,1,1,1
2007,8,French Grand Prix,Red Bull,David Coulthard,Mark Webber,36,218,13,12,0.0,0.0,0,0,1
2007,8,French Grand Prix,Red Bull,Mark Webber,David Coulthard,30,93,12,13,0.0,0.0,1,1,1
2007,8,French Grand Prix,Renault,Giancarlo Fisichella,Heikki Kovalainen,34,185,6,15,3.0,0.0,1,1,1
2007,8,French Grand Prix,Renault,Heikki Kovalainen,Giancarlo Fisichella,25,7,15,6,0.0,3.0,0,0,0
2007,8,French Grand Prix,Spyker,Adrian Sutil,Christijan Albers,24,7,,,,,,0,
2007,8,French Grand Prix,Spyker,Christijan Albers,Adrian Sutil,28,44,,,,,,1,
2007,8,French Grand Prix,Super Aguri,Anthony Davidson,Takuma Sato,28,10,,,,,,1,
2007,8,French Grand Prix,Super Aguri,Takuma Sato,Anthony Davidson,30,76,,,,,,0,
2007,8,French Grand Prix,Toro Rosso,Scott Speed,Vitantonio Liuzzi,24,25,,,,,,1,
2007,8,French Grand Prix,Toro Rosso,Vitantonio Liuzzi,Scott Speed,26,29,,,,,,0,
2007,8,French Grand Prix,Toyota,Jarno Trulli,Ralf Schumacher,32,171,,,,,,1,
2007,8,French Grand Prix,Toyota,Ralf Schumacher,Jarno Trulli,32,170,,,,,,0,
2007,8,French Grand Prix,Williams,Alexander Wurz,Nico Rosberg,33,60,14,9,0.0,0.0,0,0,0
2007,8,French Grand Prix,Williams,Nico Rosberg,Alexander Wurz,22,25,9,14,0.0,0.0,1,1,1
2007,9,British Grand Prix,BMW Sauber,Nick Heidfeld,Robert Kubica,30,123,6,4,3.0,5.0,0,0,0
2007,9,British Grand Prix,BMW Sauber,Robert Kubica,Nick Heidfeld,22,13,4,6,5.0,3.0,1,1,1
2007,9,British Grand Prix,Ferrari,Felipe Massa,Kimi Räikkönen,26,78,5,1,4.0,10.0,0,0,0
2007,9,British Grand Prix,Ferrari,Kimi Räikkönen,Felipe Massa,27,112,1,5,10.0,4.0,1,1,1
2007,9,British Grand Prix,Honda,Jenson Button,Rubens Barrichello,27,126,10,9,0.0,0.0,0,0,1
2007,9,British Grand Prix,Honda,Rubens Barrichello,Jenson Button,35,241,9,10,0.0,0.0,1,1,1
2007,9,British Grand Prix,McLaren,Fernando Alonso,Lewis Hamilton,25,95,2,3,8.0,6.0,1,0,1
2007,9,British Grand Prix,McLaren,Lewis Hamilton,Fernando Alonso,22,8,3,2,6.0,8.0,0,1,1
2007,9,British Grand Prix,Red Bull,David Coulthard,Mark Webber,36,219,,,,,,0,
2007,9,British Grand Prix,Red Bull,Mark Webber,David Coulthard,30,94,,,,,,1,
2007,9,British Grand Prix,Renault,Giancarlo Fisichella,Heikki Kovalainen,34,186,8,7,1.0,2.0,0,0,1
2007,9,British Grand Prix,Renault,Heikki Kovalainen,Giancarlo Fisichella,25,8,7,8,2.0,1.0,1,1,1
2007,9,British Grand Prix,Spyker,Adrian Sutil,Christijan Albers,24,8,,,,,,1,
2007,9,British Grand Prix,Spyker,Christijan Albers,Adrian Sutil,28,45,,,,,,0,
2007,9,British Grand Prix,Super Aguri,Anthony Davidson,Takuma Sato,28,11,,,,,,1,
2007,9,British Grand Prix,Super Aguri,Takuma Sato,Anthony Davidson,30,77,,,,,,0,
2007,9,British Grand Prix,Toro Rosso,Scott Speed,Vitantonio Liuzzi,24,26,,,,,,1,
2007,9,British Grand Prix,Toro Rosso,Vitantonio Liuzzi,Scott Speed,26,30,,,,,,0,
2007,9,British Grand Prix,Toyota,Jarno Trulli,Ralf Schumacher,32,172,,,,,,0,
2007,9,British Grand Prix,Toyota,Ralf Schumacher,Jarno Trulli,32,171,,,,,,1,
2007,9,British Grand Prix,Williams,Alexander Wurz,Nico Rosberg,33,61,13,12,0.0,0.0,0,1,1
2007,9,British Grand Prix,Williams,Nico Rosberg,Alexander Wurz,22,26,12,13,0.0,0.0,1,0,1
2007,10,European Grand Prix,BMW Sauber,Nick Heidfeld,Robert Kubica,30,124,6,7,3.0,2.0,1,1,1
2007,10,European Grand Prix,BMW Sauber,Robert Kubica,Nick Heidfeld,22,14,7,6,2.0,3.0,0,0,1
2007,10,European Grand Prix,Ferrari,Felipe Massa,Kimi Räikkönen,26,79,,,,,,0,
2007,10,European Grand Prix,Ferrari,Kimi Räikkönen,Felipe Massa,27,113,,,,,,1,
2007,10,European Grand Prix,Honda,Jenson Button,Rubens Barrichello,27,127,,,,,,0,
2007,10,European Grand Prix,Honda,Rubens Barrichello,Jenson Button,35,242,,,,,,1,
2007,10,European Grand Prix,McLaren,Fernando Alonso,Lewis Hamilton,25,96,1,9,10.0,0.0,1,1,1
2007,10,European Grand Prix,McLaren,Lewis Hamilton,Fernando Alonso,22,9,9,1,0.0,10.0,0,0,0
2007,10,European Grand Prix,Red Bull,David Coulthard,Mark Webber,36,220,5,3,4.0,6.0,0,0,0
2007,10,European Grand Prix,Red Bull,Mark Webber,David Coulthard,30,95,3,5,6.0,4.0,1,1,1
2007,10,European Grand Prix,Renault,Giancarlo Fisichella,Heikki Kovalainen,34,187,10,8,0.0,1.0,0,0,0
2007,10,European Grand Prix,Renault,Heikki Kovalainen,Giancarlo Fisichella,25,9,8,10,1.0,0.0,1,1,1
2007,10,European Grand Prix,Spyker,Adrian Sutil,Markus Winkelhock,24,9,,,,,,1,
2007,10,European Grand Prix,Spyker,Markus Winkelhock,Adrian Sutil,27,0,,,,,,0,
2007,10,European Grand Prix,Super Aguri,Anthony Davidson,Takuma Sato,28,12,,,,,,1,
2007,10,European Grand Prix,Super Aguri,Takuma Sato,Anthony Davidson,30,78,,,,,,0,
2007,10,European Grand Prix,Toro Rosso,Scott Speed,Vitantonio Liuzzi,24,27,,,,,,1,
2007,10,European Grand Prix,Toro Rosso,Vitantonio Liuzzi,Scott Speed,26,31,,,,,,0,
2007,10,European Grand Prix,Toyota,Jarno Trulli,Ralf Schumacher,33,173,,,,,,1,
2007,10,European Grand Prix,Toyota,Ralf Schumacher,Jarno Trulli,32,172,,,,,,0,
2007,10,European Grand Prix,Williams,Alexander Wurz,Nico Rosberg,33,62,,,,,,0,
2007,10,European Grand Prix,Williams,Nico Rosberg,Alexander Wurz,22,27,,,,,,1,
2007,11,Hungarian Grand Prix,BMW Sauber,Nick Heidfeld,Robert Kubica,30,125,3,5,6.0,4.0,1,1,1
2007,11,Hungarian Grand Prix,BMW Sauber,Robert Kubica,Nick Heidfeld,22,15,5,3,4.0,6.0,0,0,0
2007,11,Hungarian Grand Prix,Ferrari,Felipe Massa,Kimi Räikkönen,26,80,13,2,0.0,8.0,0,0,0
2007,11,Hungarian Grand Prix,Ferrari,Kimi Räikkönen,Felipe Massa,27,114,2,13,8.0,0.0,1,1,1
2007,11,Hungarian Grand Prix,Honda,Jenson Button,Rubens Barrichello,27,128,,,,,,1,
2007,11,Hungarian Grand Prix,Honda,Rubens Barrichello,Jenson Button,35,243,,,,,,0,
2007,11,Hungarian Grand Prix,McLaren,Fernando Alonso,Lewis Hamilton,26,97,4,1,5.0,10.0,0,1,0
2007,11,Hungarian Grand Prix,McLaren,Lewis Hamilton,Fernando Alonso,22,10,1,4,10.0,5.0,1,0,1
2007,11,Hungarian Grand Prix,Red Bull,David Coulthard,Mark Webber,36,221,11,9,0.0,0.0,0,0,0
2007,11,Hungarian Grand Prix,Red Bull,Mark Webber,David Coulthard,30,96,9,11,0.0,0.0,1,1,1
2007,11,Hungarian Grand Prix,Renault,Giancarlo Fisichella,Heikki Kovalainen,34,188,12,8,0.0,1.0,0,1,0
2007,11,Hungarian Grand Prix,Renault,Heikki Kovalainen,Giancarlo Fisichella,25,10,8,12,1.0,0.0,1,0,1
2007,11,Hungarian Grand Prix,Spyker,Adrian Sutil,Sakon Yamamoto,24,10,,,,,,1,
2007,11,Hungarian Grand Prix,Spyker,Sakon Yamamoto,Adrian Sutil,25,7,,,,,,0,
2007,11,Hungarian Grand Prix,Super Aguri,Anthony Davidson,Takuma Sato,28,13,,,,,,1,
2007,11,Hungarian Grand Prix,Super Aguri,Takuma Sato,Anthony Davidson,30,79,,,,,,0,
2007,11,Hungarian Grand Prix,Toro Rosso,Sebastian Vettel,Vitantonio Liuzzi,20,1,,,,,,0,
2007,11,Hungarian Grand Prix,Toro Rosso,Vitantonio Liuzzi,Sebastian Vettel,26,32,,,,,,1,
2007,11,Hungarian Grand Prix,Toyota,Jarno Trulli,Ralf Schumacher,33,174,10,6,0.0,3.0,0,0,0
2007,11,Hungarian Grand Prix,Toyota,Ralf Schumacher,Jarno Trulli,32,173,6,10,3.0,0.0,1,1,1
2007,11,Hungarian Grand Prix,Williams,Alexander Wurz,Nico Rosberg,33,63,14,7,0.0,2.0,0,0,0
2007,11,Hungarian Grand Prix,Williams,Nico Rosberg,Alexander Wurz,22,28,7,14,2.0,0.0,1,1,1
2007,12,Turkish Grand Prix,BMW Sauber,Nick Heidfeld,Robert Kubica,30,126,4,8,5.0,1.0,1,0,1
2007,12,Turkish Grand Prix,BMW Sauber,Robert Kubica,Nick Heidfeld,22,16,8,4,1.0,5.0,0,1,0
2007,12,Turkish Grand Prix,Ferrari,Felipe Massa,Kimi Räikkönen,26,81,1,2,10.0,8.0,1,1,1
2007,12,Turkish Grand Prix,Ferrari,Kimi Räikkönen,Felipe Massa,27,115,2,1,8.0,10.0,0,0,1
2007,12,Turkish Grand Prix,Honda,Jenson Button,Rubens Barrichello,27,129,13,17,0.0,0.0,1,1,1
2007,12,Turkish Grand Prix,Honda,Rubens Barrichello,Jenson Button,35,244,17,13,0.0,0.0,0,0,0
2007,12,Turkish Grand Prix,McLaren,Fernando Alonso,Lewis Hamilton,26,98,3,5,6.0,4.0,1,0,1
2007,12,Turkish Grand Prix,McLaren,Lewis Hamilton,Fernando Alonso,22,11,5,3,4.0,6.0,0,1,0
2007,12,Turkish Grand Prix,Red Bull,David Coulthard,Mark Webber,36,222,,,,,,0,
2007,12,Turkish Grand Prix,Red Bull,Mark Webber,David Coulthard,30,97,,,,,,1,
2007,12,Turkish Grand Prix,Renault,Giancarlo Fisichella,Heikki Kovalainen,34,189,9,6,0.0,3.0,0,0,0
2007,12,Turkish Grand Prix,Renault,Heikki Kovalainen,Giancarlo Fisichella,25,11,6,9,3.0,0.0,1,1,1
2007,12,Turkish Grand Prix,Spyker,Adrian Sutil,Sakon Yamamoto,24,11,,,,,,1,
2007,12,Turkish Grand Prix,Spyker,Sakon Yamamoto,Adrian Sutil,25,8,,,,,,0,
2007,12,Turkish Grand Prix,Super Aguri,Anthony Davidson,Takuma Sato,28,14,14,18,0.0,0.0,1,1,1
2007,12,Turkish Grand Prix,Super Aguri,Takuma Sato,Anthony Davidson,30,80,18,14,0.0,0.0,0,0,0
2007,12,Turkish Grand Prix,Toro Rosso,Sebastian Vettel,Vitantonio Liuzzi,20,2,19,15,0.0,0.0,0,0,0
2007,12,Turkish Grand Prix,Toro Rosso,Vitantonio Liuzzi,Sebastian Vettel,27,33,15,19,0.0,0.0,1,1,1
2007,12,Turkish Grand Prix,Toyota,Jarno Trulli,Ralf Schumacher,33,175,16,12,0.0,0.0,0,1,0
2007,12,Turkish Grand Prix,Toyota,Ralf Schumacher,Jarno Trulli,32,174,12,16,0.0,0.0,1,0,1
2007,12,Turkish Grand Prix,Williams,Alexander Wurz,Nico Rosberg,33,64,11,7,0.0,2.0,0,0,0
2007,12,Turkish Grand Prix,Williams,Nico Rosberg,Alexander Wurz,22,29,7,11,2.0,0.0,1,1,1
2007,13,Italian Grand Prix,BMW Sauber,Nick Heidfeld,Robert Kubica,30,127,4,5,5.0,4.0,1,1,1
2007,13,Italian Grand Prix,BMW Sauber,Robert Kubica,Nick Heidfeld,22,17,5,4,4.0,5.0,0,0,1
2007,13,Italian Grand Prix,Ferrari,Felipe Massa,Kimi Räikkönen,26,82,,,,,,1,
2007,13,Italian Grand Prix,Ferrari,Kimi Räikkönen,Felipe Massa,27,116,,,,,,0,
2007,13,Italian Grand Prix,Honda,Jenson Button,Rubens Barrichello,27,130,8,10,1.0,0.0,1,1,1
2007,13,Italian Grand Prix,Honda,Rubens Barrichello,Jenson Button,35,245,10,8,0.0,1.0,0,0,0
2007,13,Italian Grand Prix,McLaren,Fernando Alonso,Lewis Hamilton,26,99,1,2,10.0,8.0,1,1,1
2007,13,Italian Grand Prix,McLaren,Lewis Hamilton,Fernando Alonso,22,12,2,1,8.0,10.0,0,0,1
2007,13,Italian Grand Prix,Red Bull,David Coulthard,Mark Webber,36,223,,,,,,0,
2007,13,Italian Grand Prix,Red Bull,Mark Webber,David Coulthard,31,98,,,,,,1,
2007,13,Italian Grand Prix,Renault,Giancarlo Fisichella,Heikki Kovalainen,34,190,12,7,0.0,2.0,0,0,0
2007,13,Italian Grand Prix,Renault,Heikki Kovalainen,Giancarlo Fisichella,25,12,7,12,2.0,0.0,1,1,1
2007,13,Italian Grand Prix,Spyker,Adrian Sutil,Sakon Yamamoto,24,12,19,20,0.0,0.0,1,1,1
2007,13,Italian Grand Prix,Spyker,Sakon Yamamoto,Adrian Sutil,25,9,20,19,0.0,0.0,0,0,1
2007,13,Italian Grand Prix,Super Aguri,Anthony Davidson,Takuma Sato,28,15,14,16,0.0,0.0,1,1,1
2007,13,Italian Grand Prix,Super Aguri,Takuma Sato,Anthony Davidson,30,81,16,14,0.0,0.0,0,0,0
2007,13,Italian Grand Prix,Toro Rosso,Sebastian Vettel,Vitantonio Liuzzi,20,3,18,17,0.0,0.0,0,1,1
2007,13,Italian Grand Prix,Toro Rosso,Vitantonio Liuzzi,Sebastian Vettel,27,34,17,18,0.0,0.0,1,0,1
2007,13,Italian Grand Prix,Toyota,Jarno Trulli,Ralf Schumacher,33,176,11,15,0.0,0.0,1,1,1
2007,13,Italian Grand Prix,Toyota,Ralf Schumacher,Jarno Trulli,32,175,15,11,0.0,0.0,0,0,0
2007,13,Italian Grand Prix,Williams,Alexander Wurz,Nico Rosberg,33,65,13,6,0.0,3.0,0,0,0
2007,13,Italian Grand Prix,Williams,Nico Rosberg,Alexander Wurz,22,30,6,13,3.0,0.0,1,1,1
2007,14,Belgian Grand Prix,BMW Sauber,Nick Heidfeld,Robert Kubica,30,128,5,9,4.0,0.0,1,1,1
2007,14,Belgian Grand Prix,BMW Sauber,Robert Kubica,Nick Heidfeld,22,18,9,5,0.0,4.0,0,0,0
2007,14,Belgian Grand Prix,Ferrari,Felipe Massa,Kimi Räikkönen,26,83,2,1,8.0,10.0,0,0,1
2007,14,Belgian Grand Prix,Ferrari,Kimi Räikkönen,Felipe Massa,27,117,1,2,10.0,8.0,1,1,1
2007,14,Belgian Grand Prix,Honda,Jenson Button,Rubens Barrichello,27,131,,,,,,1,
2007,14,Belgian Grand Prix,Honda,Rubens Barrichello,Jenson Button,35,246,,,,,,0,
2007,14,Belgian Grand Prix,McLaren,Fernando Alonso,Lewis Hamilton,26,100,3,4,6.0,5.0,1,1,1
2007,14,Belgian Grand Prix,McLaren,Lewis Hamilton,Fernando Alonso,22,13,4,3,5.0,6.0,0,0,1
2007,14,Belgian Grand Prix,Red Bull,David Coulthard,Mark Webber,36,224,,,,,,0,
2007,14,Belgian Grand Prix,Red Bull,Mark Webber,David Coulthard,31,99,,,,,,1,
2007,14,Belgian Grand Prix,Renault,Giancarlo Fisichella,Heikki Kovalainen,34,191,,,,,,0,
2007,14,Belgian Grand Prix,Renault,Heikki Kovalainen,Giancarlo Fisichella,25,13,,,,,,1,
2007,14,Belgian Grand Prix,Spyker,Adrian Sutil,Sakon Yamamoto,24,13,14,17,0.0,0.0,1,1,1
2007,14,Belgian Grand Prix,Spyker,Sakon Yamamoto,Adrian Sutil,25,10,17,14,0.0,0.0,0,0,0
2007,14,Belgian Grand Prix,Super Aguri,Anthony Davidson,Takuma Sato,28,16,16,15,0.0,0.0,0,0,1
2007,14,Belgian Grand Prix,Super Aguri,Takuma Sato,Anthony Davidson,30,82,15,16,0.0,0.0,1,1,1
2007,14,Belgian Grand Prix,Toro Rosso,Sebastian Vettel,Vitantonio Liuzzi,20,4,,,,,,0,
2007,14,Belgian Grand Prix,Toro Rosso,Vitantonio Liuzzi,Sebastian Vettel,27,35,,,,,,1,
2007,14,Belgian Grand Prix,Toyota,Jarno Trulli,Ralf Schumacher,33,177,11,10,0.0,0.0,0,1,1
2007,14,Belgian Grand Prix,Toyota,Ralf Schumacher,Jarno Trulli,32,176,10,11,0.0,0.0,1,0,1
2007,14,Belgian Grand Prix,Williams,Alexander Wurz,Nico Rosberg,33,66,,,,,,0,
2007,14,Belgian Grand Prix,Williams,Nico Rosberg,Alexander Wurz,22,31,,,,,,1,
2007,15,Japanese Grand Prix,BMW Sauber,Nick Heidfeld,Robert Kubica,30,129,,,,,,1,
2007,15,Japanese Grand Prix,BMW Sauber,Robert Kubica,Nick Heidfeld,22,19,,,,,,0,
2007,15,Japanese Grand Prix,Ferrari,Felipe Massa,Kimi Räikkönen,26,84,6,3,3.0,6.0,0,0,0
2007,15,Japanese Grand Prix,Ferrari,Kimi Räikkönen,Felipe Massa,27,118,3,6,6.0,3.0,1,1,1
2007,15,Japanese Grand Prix,Honda,Jenson Button,Rubens Barrichello,27,132,,,,,,1,
2007,15,Japanese Grand Prix,Honda,Rubens Barrichello,Jenson Button,35,247,,,,,,0,
2007,15,Japanese Grand Prix,McLaren,Fernando Alonso,Lewis Hamilton,26,101,,,,,,0,
2007,15,Japanese Grand Prix,McLaren,Lewis Hamilton,Fernando Alonso,22,14,,,,,,1,
2007,15,Japanese Grand Prix,Red Bull,David Coulthard,Mark Webber,36,225,,,,,,0,
2007,15,Japanese Grand Prix,Red Bull,Mark Webber,David Coulthard,31,100,,,,,,1,
2007,15,Japanese Grand Prix,Renault,Giancarlo Fisichella,Heikki Kovalainen,34,192,5,2,4.0,8.0,0,1,0
2007,15,Japanese Grand Prix,Renault,Heikki Kovalainen,Giancarlo Fisichella,25,14,2,5,8.0,4.0,1,0,1
2007,15,Japanese Grand Prix,Spyker,Adrian Sutil,Sakon Yamamoto,24,14,8,12,1.0,0.0,1,1,1
2007,15,Japanese Grand Prix,Spyker,Sakon Yamamoto,Adrian Sutil,25,11,12,8,0.0,1.0,0,0,0
2007,15,Japanese Grand Prix,Super Aguri,Anthony Davidson,Takuma Sato,28,17,,,,,,1,
2007,15,Japanese Grand Prix,Super Aguri,Takuma Sato,Anthony Davidson,30,83,,,,,,0,
2007,15,Japanese Grand Prix,Toro Rosso,Sebastian Vettel,Vitantonio Liuzzi,20,5,,,,,,1,
2007,15,Japanese Grand Prix,Toro Rosso,Vitantonio Liuzzi,Sebastian Vettel,27,36,,,,,,0,
2007,15,Japanese Grand Prix,Toyota,Jarno Trulli,Ralf Schumacher,33,178,,,,,,1,
2007,15,Japanese Grand Prix,Toyota,Ralf Schumacher,Jarno Trulli,32,177,,,,,,0,
2007,15,Japanese Grand Prix,Williams,Alexander Wurz,Nico Rosberg,33,67,,,,,,0,
2007,15,Japanese Grand Prix,Williams,Nico Rosberg,Alexander Wurz,22,32,,,,,,1,
2007,16,Chinese Grand Prix,BMW Sauber,Nick Heidfeld,Robert Kubica,30,130,,,,,,1,
2007,16,Chinese Grand Prix,BMW Sauber,Robert Kubica,Nick Heidfeld,22,20,,,,,,0,
2007,16,Chinese Grand Prix,Ferrari,Felipe Massa,Kimi Räikkönen,26,85,3,1,6.0,10.0,0,0,0
2007,16,Chinese Grand Prix,Ferrari,Kimi Räikkönen,Felipe Massa,27,119,1,3,10.0,6.0,1,1,1
2007,16,Chinese Grand Prix,Honda,Jenson Button,Rubens Barrichello,27,133,5,15,4.0,0.0,1,1,1
2007,16,Chinese Grand Prix,Honda,Rubens Barrichello,Jenson Button,35,248,15,5,0.0,4.0,0,0,0
2007,16,Chinese Grand Prix,McLaren,Fernando Alonso,Lewis Hamilton,26,102,,,,,,0,
2007,16,Chinese Grand Prix,McLaren,Lewis Hamilton,Fernando Alonso,22,15,,,,,,1,
2007,16,Chinese Grand Prix,Red Bull,David Coulthard,Mark Webber,36,226,8,10,1.0,0.0,1,1,1
2007,16,Chinese Grand Prix,Red Bull,Mark Webber,David Coulthard,31,101,10,8,0.0,1.0,0,0,0
2007,16,Chinese Grand Prix,Renault,Giancarlo Fisichella,Heikki Kovalainen,34,193,11,9,0.0,0.0,0,0,0
2007,16,Chinese Grand Prix,Renault,Heikki Kovalainen,Giancarlo Fisichella,25,15,9,11,0.0,0.0,1,1,1
2007,16,Chinese Grand Prix,Spyker,Adrian Sutil,Sakon Yamamoto,24,15,,,,,,1,
2007,16,Chinese Grand Prix,Spyker,Sakon Yamamoto,Adrian Sutil,25,12,,,,,,0,
2007,16,Chinese Grand Prix,Super Aguri,Anthony Davidson,Takuma Sato,28,18,,,,,,1,
2007,16,Chinese Grand Prix,Super Aguri,Takuma Sato,Anthony Davidson,30,84,,,,,,0,
2007,16,Chinese Grand Prix,Toro Rosso,Sebastian Vettel,Vitantonio Liuzzi,20,6,4,6,5.0,3.0,1,0,1
2007,16,Chinese Grand Prix,Toro Rosso,Vitantonio Liuzzi,Sebastian Vettel,27,37,6,4,3.0,5.0,0,1,0
2007,16,Chinese Grand Prix,Toyota,Jarno Trulli,Ralf Schumacher,33,179,,,,,,0,
2007,16,Chinese Grand Prix,Toyota,Ralf Schumacher,Jarno Trulli,32,178,,,,,,1,
2007,16,Chinese Grand Prix,Williams,Alexander Wurz,Nico Rosberg,33,68,12,16,0.0,0.0,1,0,1
2007,16,Chinese Grand Prix,Williams,Nico Rosberg,Alexander Wurz,22,33,16,12,0.0,0.0,0,1,0
2007,17,Brazilian Grand Prix,BMW Sauber,Nick Heidfeld,Robert Kubica,30,131,6,5,3.0,4.0,0,1,1
2007,17,Brazilian Grand Prix,BMW Sauber,Robert Kubica,Nick Heidfeld,22,21,5,6,4.0,3.0,1,0,1
2007,17,Brazilian Grand Prix,Ferrari,Felipe Massa,Kimi Räikkönen,26,86,2,1,8.0,10.0,0,1,1
2007,17,Brazilian Grand Prix,Ferrari,Kimi Räikkönen,Felipe Massa,28,120,1,2,10.0,8.0,1,0,1
2007,17,Brazilian Grand Prix,Honda,Jenson Button,Rubens Barrichello,27,134,,,,,,0,
2007,17,Brazilian Grand Prix,Honda,Rubens Barrichello,Jenson Button,35,249,,,,,,1,
2007,17,Brazilian Grand Prix,McLaren,Fernando Alonso,Lewis Hamilton,26,103,3,7,6.0,2.0,1,0,1
2007,17,Brazilian Grand Prix,McLaren,Lewis Hamilton,Fernando Alonso,22,16,7,3,2.0,6.0,0,1,0
2007,17,Brazilian Grand Prix,Red Bull,David Coulthard,Mark Webber,36,227,,,,,,0,
2007,17,Brazilian Grand Prix,Red Bull,Mark Webber,David Coulthard,31,102,,,,,,1,
2007,17,Brazilian Grand Prix,Renault,Giancarlo Fisichella,Heikki Kovalainen,34,194,,,,,,1,
2007,17,Brazilian Grand Prix,Renault,Heikki Kovalainen,Giancarlo Fisichella,26,16,,,,,,0,
2007,17,Brazilian Grand Prix,Spyker,Adrian Sutil,Sakon Yamamoto,24,16,,,,,,1,
2007,17,Brazilian Grand Prix,Spyker,Sakon Yamamoto,Adrian Sutil,25,13,,,,,,0,
2007,17,Brazilian Grand Prix,Super Aguri,Anthony Davidson,Takuma Sato,28,19,14,12,0.0,0.0,0,0,0
2007,17,Brazilian Grand Prix,Super Aguri,Takuma Sato,Anthony Davidson,30,85,12,14,0.0,0.0,1,1,1
2007,17,Brazilian Grand Prix,Toro Rosso,Sebastian Vettel,Vitantonio Liuzzi,20,7,,,,,,1,
2007,17,Brazilian Grand Prix,Toro Rosso,Vitantonio Liuzzi,Sebastian Vettel,27,38,,,,,,0,
2007,17,Brazilian Grand Prix,Toyota,Jarno Trulli,Ralf Schumacher,33,180,8,11,1.0,0.0,1,1,1
2007,17,Brazilian Grand Prix,Toyota,Ralf Schumacher,Jarno Trulli,32,179,11,8,0.0,1.0,0,0,0
2007,17,Brazilian Grand Prix,Williams,Kazuki Nakajima,Nico Rosberg,22,0,10,4,0.0,5.0,0,0,0
2007,17,Brazilian Grand Prix,Williams,Nico Rosberg,Kazuki Nakajima,22,34,4,10,5.0,0.0,1,1,1
2008,1,Australian Grand Prix,BMW Sauber,Nick Heidfeld,Robert Kubica,30,132,,,,,,0,
2008,1,Australian Grand Prix,BMW Sauber,Robert Kubica,Nick Heidfeld,23,22,,,,,,1,
2008,1,Australian Grand Prix,Ferrari,Felipe Massa,Kimi Räikkönen,26,87,,,,,,1,
2008,1,Australian Grand Prix,Ferrari,Kimi Räikkönen,Felipe Massa,28,121,,,,,,0,
2008,1,Australian Grand Prix,Force India,Adrian Sutil,Giancarlo Fisichella,25,17,,,,,,0,
2008,1,Australian Grand Prix,Force India,Giancarlo Fisichella,Adrian Sutil,35,195,,,,,,1,
2008,1,Australian Grand Prix,Honda,Jenson Button,Rubens Barrichello,28,135,,,,,,0,
2008,1,Australian Grand Prix,Honda,Rubens Barrichello,Jenson Button,35,250,,,,,,1,
2008,1,Australian Grand Prix,McLaren,Heikki Kovalainen,Lewis Hamilton,26,17,5,1,4.0,10.0,0,0,0
2008,1,Australian Grand Prix,McLaren,Lewis Hamilton,Heikki Kovalainen,23,17,1,5,10.0,4.0,1,1,1
2008,1,Australian Grand Prix,Red Bull,David Coulthard,Mark Webber,36,228,,,,,,1,
2008,1,Australian Grand Prix,Red Bull,Mark Webber,David Coulthard,31,103,,,,,,0,
2008,1,Australian Grand Prix,Renault,Fernando Alonso,Nelson Piquet Jr.,26,104,,,,,,1,
2008,1,Australian Grand Prix,Renault,Nelson Piquet Jr.,Fernando Alonso,22,0,,,,,,0,
2008,1,Australian Grand Prix,Super Aguri,Anthony Davidson,Takuma Sato,28,20,,,,,,0,
2008,1,Australian Grand Prix,Super Aguri,Takuma Sato,Anthony Davidson,31,86,,,,,,1,
2008,1,Australian Grand Prix,Toro Rosso,Sebastian Vettel,Sébastien Bourdais,20,8,,,,,,1,
2008,1,Australian Grand Prix,Toro Rosso,Sébastien Bourdais,Sebastian Vettel,29,0,,,,,,0,
2008,1,Australian Grand Prix,Toyota,Jarno Trulli,Timo Glock,33,181,,,,,,1,
2008,1,Australian Grand Prix,Toyota,Timo Glock,Jarno Trulli,25,4,,,,,,0,
2008,1,Australian Grand Prix,Williams,Kazuki Nakajima,Nico Rosberg,23,1,6,3,3.0,6.0,0,0,0
2008,1,Australian Grand Prix,Williams,Nico Rosberg,Kazuki Nakajima,22,35,3,6,6.0,3.0,1,1,1
2008,2,Malaysian Grand Prix,BMW Sauber,Nick Heidfeld,Robert Kubica,30,133,6,2,3.0,8.0,0,0,0
2008,2,Malaysian Grand Prix,BMW Sauber,Robert Kubica,Nick Heidfeld,23,23,2,6,8.0,3.0,1,1,1
2008,2,Malaysian Grand Prix,Ferrari,Felipe Massa,Kimi Räikkönen,26,88,,,,,,1,
2008,2,Malaysian Grand Prix,Ferrari,Kimi Räikkönen,Felipe Massa,28,122,,,,,,0,
2008,2,Malaysian Grand Prix,Force India,Adrian Sutil,Giancarlo Fisichella,25,18,,,,,,0,
2008,2,Malaysian Grand Prix,Force India,Giancarlo Fisichella,Adrian Sutil,35,196,,,,,,1,
2008,2,Malaysian Grand Prix,Honda,Jenson Button,Rubens Barrichello,28,136,10,13,0.0,0.0,1,1,1
2008,2,Malaysian Grand Prix,Honda,Rubens Barrichello,Jenson Button,35,251,13,10,0.0,0.0,0,0,0
2008,2,Malaysian Grand Prix,McLaren,Heikki Kovalainen,Lewis Hamilton,26,18,3,5,6.0,4.0,1,1,1
2008,2,Malaysian Grand Prix,McLaren,Lewis Hamilton,Heikki Kovalainen,23,18,5,3,4.0,6.0,0,0,0
2008,2,Malaysian Grand Prix,Red Bull,David Coulthard,Mark Webber,36,229,9,7,0.0,2.0,0,0,0
2008,2,Malaysian Grand Prix,Red Bull,Mark Webber,David Coulthard,31,104,7,9,2.0,0.0,1,1,1
2008,2,Malaysian Grand Prix,Renault,Fernando Alonso,Nelson Piquet Jr.,26,105,8,11,1.0,0.0,1,1,1
2008,2,Malaysian Grand Prix,Renault,Nelson Piquet Jr.,Fernando Alonso,22,1,11,8,0.0,1.0,0,0,0
2008,2,Malaysian Grand Prix,Super Aguri,Anthony Davidson,Takuma Sato,28,21,15,16,0.0,0.0,1,0,1
2008,2,Malaysian Grand Prix,Super Aguri,Takuma Sato,Anthony Davidson,31,87,16,15,0.0,0.0,0,1,1
2008,2,Malaysian Grand Prix,Toro Rosso,Sebastian Vettel,Sébastien Bourdais,20,9,,,,,,1,
2008,2,Malaysian Grand Prix,Toro Rosso,Sébastien Bourdais,Sebastian Vettel,29,1,,,,,,0,
2008,2,Malaysian Grand Prix,Toyota,Jarno Trulli,Timo Glock,33,182,,,,,,1,
2008,2,Malaysian Grand Prix,Toyota,Timo Glock,Jarno Trulli,26,5,,,,,,0,
2008,2,Malaysian Grand Prix,Williams,Kazuki Nakajima,Nico Rosberg,23,2,17,14,0.0,0.0,0,0,0
2008,2,Malaysian Grand Prix,Williams,Nico Rosberg,Kazuki Nakajima,22,36,14,17,0.0,0.0,1,1,1
2008,3,Bahrain Grand Prix,BMW Sauber,Nick Heidfeld,Robert Kubica,30,134,4,3,5.0,6.0,0,0,1
2008,3,Bahrain Grand Prix,BMW Sauber,Robert Kubica,Nick Heidfeld,23,24,3,4,6.0,5.0,1,1,1
2008,3,Bahrain Grand Prix,Ferrari,Felipe Massa,Kimi Räikkönen,26,89,1,2,10.0,8.0,1,1,1
2008,3,Bahrain Grand Prix,Ferrari,Kimi Räikkönen,Felipe Massa,28,123,2,1,8.0,10.0,0,0,1
2008,3,Bahrain Grand Prix,Force India,Adrian Sutil,Giancarlo Fisichella,25,19,19,12,0.0,0.0,0,0,0
2008,3,Bahrain Grand Prix,Force India,Giancarlo Fisichella,Adrian Sutil,35,197,12,19,0.0,0.0,1,1,1
2008,3,Bahrain Grand Prix,Honda,Jenson Button,Rubens Barrichello,28,137,,,,,,1,
2008,3,Bahrain Grand Prix,Honda,Rubens Barrichello,Jenson Button,35,252,,,,,,0,
2008,3,Bahrain Grand Prix,McLaren,Heikki Kovalainen,Lewis Hamilton,26,19,5,13,4.0,0.0,1,0,1
2008,3,Bahrain Grand Prix,McLaren,Lewis Hamilton,Heikki Kovalainen,23,19,13,5,0.0,4.0,0,1,0
2008,3,Bahrain Grand Prix,Red Bull,David Coulthard,Mark Webber,37,230,18,7,0.0,2.0,0,0,0
2008,3,Bahrain Grand Prix,Red Bull,Mark Webber,David Coulthard,31,105,7,18,2.0,0.0,1,1,1
2008,3,Bahrain Grand Prix,Renault,Fernando Alonso,Nelson Piquet Jr.,26,106,,,,,,1,
2008,3,Bahrain Grand Prix,Renault,Nelson Piquet Jr.,Fernando Alonso,22,2,,,,,,0,
2008,3,Bahrain Grand Prix,Super Aguri,Anthony Davidson,Takuma Sato,28,22,16,17,0.0,0.0,1,1,1
2008,3,Bahrain Grand Prix,Super Aguri,Takuma Sato,Anthony Davidson,31,88,17,16,0.0,0.0,0,0,1
2008,3,Bahrain Grand Prix,Toro Rosso,Sebastian Vettel,Sébastien Bourdais,20,10,,,,,,0,
2008,3,Bahrain Grand Prix,Toro Rosso,Sébastien Bourdais,Sebastian Vettel,29,2,,,,,,1,
2008,3,Bahrain Grand Prix,Toyota,Jarno Trulli,Timo Glock,33,183,6,9,3.0,0.0,1,1,1
2008,3,Bahrain Grand Prix,Toyota,Timo Glock,Jarno Trulli,26,6,9,6,0.0,3.0,0,0,0
2008,3,Bahrain Grand Prix,Williams,Kazuki Nakajima,Nico Rosberg,23,3,14,8,0.0,1.0,0,0,0
2008,3,Bahrain Grand Prix,Williams,Nico Rosberg,Kazuki Nakajima,22,37,8,14,1.0,0.0,1,1,1
2008,4,Spanish Grand Prix,BMW Sauber,Nick Heidfeld,Robert Kubica,30,135,9,4,0.0,5.0,0,0,0
2008,4,Spanish Grand Prix,BMW Sauber,Robert Kubica,Nick Heidfeld,23,25,4,9,5.0,0.0,1,1,1
2008,4,Spanish Grand Prix,Ferrari,Felipe Massa,Kimi Räikkönen,27,90,2,1,8.0,10.0,0,0,1
2008,4,Spanish Grand Prix,Ferrari,Kimi Räikkönen,Felipe Massa,28,124,1,2,10.0,8.0,1,1,1
2008,4,Spanish Grand Prix,Force India,Adrian Sutil,Giancarlo Fisichella,25,20,,,,,,0,
2008,4,Spanish Grand Prix,Force India,Giancarlo Fisichella,Adrian Sutil,35,198,,,,,,1,
2008,4,Spanish Grand Prix,Honda,Jenson Button,Rubens Barrichello,28,138,,,,,,0,
2008,4,Spanish Grand Prix,Honda,Rubens Barrichello,Jenson Button,35,253,,,,,,1,
2008,4,Spanish Grand Prix,McLaren,Heikki Kovalainen,Lewis Hamilton,26,20,,,,,,0,
2008,4,Spanish Grand Prix,McLaren,Lewis Hamilton,Heikki Kovalainen,23,20,,,,,,1,
2008,4,Spanish Grand Prix,Red Bull,David Coulthard,Mark Webber,37,231,12,5,0.0,4.0,0,0,0
2008,4,Spanish Grand Prix,Red Bull,Mark Webber,David Coulthard,31,106,5,12,4.0,0.0,1,1,1
2008,4,Spanish Grand Prix,Renault,Fernando Alonso,Nelson Piquet Jr.,26,107,,,,,,1,
2008,4,Spanish Grand Prix,Renault,Nelson Piquet Jr.,Fernando Alonso,22,3,,,,,,0,
2008,4,Spanish Grand Prix,Super Aguri,Anthony Davidson,Takuma Sato,29,23,,,,,,1,
2008,4,Spanish Grand Prix,Super Aguri,Takuma Sato,Anthony Davidson,31,89,,,,,,0,
2008,4,Spanish Grand Prix,Toro Rosso,Sebastian Vettel,Sébastien Bourdais,20,11,,,,,,0,
2008,4,Spanish Grand Prix,Toro Rosso,Sébastien Bourdais,Sebastian Vettel,29,3,,,,,,1,
2008,4,Spanish Grand Prix,Toyota,Jarno Trulli,Timo Glock,33,184,8,11,1.0,0.0,1,1,1
2008,4,Spanish Grand Prix,Toyota,Timo Glock,Jarno Trulli,26,7,11,8,0.0,1.0,0,0,0
2008,4,Spanish Grand Prix,Williams,Kazuki Nakajima,Nico Rosberg,23,4,,,,,,1,
2008,4,Spanish Grand Prix,Williams,Nico Rosberg,Kazuki Nakajima,22,38,,,,,,0,
2008,5,Turkish Grand Prix,BMW Sauber,Nick Heidfeld,Robert Kubica,31,136,5,4,4.0,5.0,0,0,1
2008,5,Turkish Grand Prix,BMW Sauber,Robert Kubica,Nick Heidfeld,23,26,4,5,5.0,4.0,1,1,1
2008,5,Turkish Grand Prix,Ferrari,Felipe Massa,Kimi Räikkönen,27,91,1,3,10.0,6.0,1,1,1
2008,5,Turkish Grand Prix,Ferrari,Kimi Räikkönen,Felipe Massa,28,125,3,1,6.0,10.0,0,0,0
2008,5,Turkish Grand Prix,Force India,Adrian Sutil,Giancarlo Fisichella,25,21,,,,,,0,
2008,5,Turkish Grand Prix,Force India,Giancarlo Fisichella,Adrian Sutil,35,199,,,,,,1,
2008,5,Turkish Grand Prix,Honda,Jenson Button,Rubens Barrichello,28,139,11,14,0.0,0.0,1,0,1
2008,5,Turkish Grand Prix,Honda,Rubens Barrichello,Jenson Button,35,254,14,11,0.0,0.0,0,1,0
2008,5,Turkish Grand Prix,McLaren,Heikki Kovalainen,Lewis Hamilton,26,21,12,2,0.0,8.0,0,1,0
2008,5,Turkish Grand Prix,McLaren,Lewis Hamilton,Heikki Kovalainen,23,21,2,12,8.0,0.0,1,0,1
2008,5,Turkish Grand Prix,Red Bull,David Coulthard,Mark Webber,37,232,9,7,0.0,2.0,0,0,0
2008,5,Turkish Grand Prix,Red Bull,Mark Webber,David Coulthard,31,107,7,9,2.0,0.0,1,1,1
2008,5,Turkish Grand Prix,Renault,Fernando Alonso,Nelson Piquet Jr.,26,108,6,15,3.0,0.0,1,1,1
2008,5,Turkish Grand Prix,Renault,Nelson Piquet Jr.,Fernando Alonso,22,4,15,6,0.0,3.0,0,0,0
2008,5,Turkish Grand Prix,Toro Rosso,Sebastian Vettel,Sébastien Bourdais,20,12,,,,,,1,
2008,5,Turkish Grand Prix,Toro Rosso,Sébastien Bourdais,Sebastian Vettel,29,4,,,,,,0,
2008,5,Turkish Grand Prix,Toyota,Jarno Trulli,Timo Glock,33,185,10,13,0.0,0.0,1,1,1
2008,5,Turkish Grand Prix,Toyota,Timo Glock,Jarno Trulli,26,8,13,10,0.0,0.0,0,0,0
2008,5,Turkish Grand Prix,Williams,Kazuki Nakajima,Nico Rosberg,23,5,,,,,,0,
2008,5,Turkish Grand Prix,Williams,Nico Rosberg,Kazuki Nakajima,22,39,,,,,,1,
2008,6,Monaco Grand Prix,BMW Sauber,Nick Heidfeld,Robert Kubica,31,137,14,2,0.0,8.0,0,0,0
2008,6,Monaco Grand Prix,BMW Sauber,Robert Kubica,Nick Heidfeld,23,27,2,14,8.0,0.0,1,1,1
2008,6,Monaco Grand Prix,Ferrari,Felipe Massa,Kimi Räikkönen,27,92,3,9,6.0,0.0,1,1,1
2008,6,Monaco Grand Prix,Ferrari,Kimi Räikkönen,Felipe Massa,28,126,9,3,0.0,6.0,0,0,0
2008,6,Monaco Grand Prix,Force India,Adrian Sutil,Giancarlo Fisichella,25,22,,,,,,1,
2008,6,Monaco Grand Prix,Force India,Giancarlo Fisichella,Adrian Sutil,35,200,,,,,,0,
2008,6,Monaco Grand Prix,Honda,Jenson Button,Rubens Barrichello,28,140,11,6,0.0,3.0,0,1,0
2008,6,Monaco Grand Prix,Honda,Rubens Barrichello,Jenson Button,36,255,6,11,3.0,0.0,1,0,1
2008,6,Monaco Grand Prix,McLaren,Heikki Kovalainen,Lewis Hamilton,26,22,8,1,1.0,10.0,0,0,0
2008,6,Monaco Grand Prix,McLaren,Lewis Hamilton,Heikki Kovalainen,23,22,1,8,10.0,1.0,1,1,1
2008,6,Monaco Grand Prix,Red Bull,David Coulthard,Mark Webber,37,233,,,,,,0,
2008,6,Monaco Grand Prix,Red Bull,Mark Webber,David Coulthard,31,108,,,,,,1,
2008,6,Monaco Grand Prix,Renault,Fernando Alonso,Nelson Piquet Jr.,26,109,,,,,,1,
2008,6,Monaco Grand Prix,Renault,Nelson Piquet Jr.,Fernando Alonso,22,5,,,,,,0,
2008,6,Monaco Grand Prix,Toro Rosso,Sebastian Vettel,Sébastien Bourdais,20,13,,,,,,0,
2008,6,Monaco Grand Prix,Toro Rosso,Sébastien Bourdais,Sebastian Vettel,29,5,,,,,,1,
2008,6,Monaco Grand Prix,Toyota,Jarno Trulli,Timo Glock,33,186,13,12,0.0,0.0,0,1,1
2008,6,Monaco Grand Prix,Toyota,Timo Glock,Jarno Trulli,26,9,12,13,0.0,0.0,1,0,1
2008,6,Monaco Grand Prix,Williams,Kazuki Nakajima,Nico Rosberg,23,6,,,,,,0,
2008,6,Monaco Grand Prix,Williams,Nico Rosberg,Kazuki Nakajima,22,40,,,,,,1,
2008,7,Canadian Grand Prix,BMW Sauber,Nick Heidfeld,Robert Kubica,31,138,2,1,8.0,10.0,0,0,1
2008,7,Canadian Grand Prix,BMW Sauber,Robert Kubica,Nick Heidfeld,23,28,1,2,10.0,8.0,1,1,1
2008,7,Canadian Grand Prix,Ferrari,Felipe Massa,Kimi Räikkönen,27,93,,,,,,0,
2008,7,Canadian Grand Prix,Ferrari,Kimi Räikkönen,Felipe Massa,28,127,,,,,,1,
2008,7,Canadian Grand Prix,Force India,Adrian Sutil,Giancarlo Fisichella,25,23,,,,,,1,
2008,7,Canadian Grand Prix,Force India,Giancarlo Fisichella,Adrian Sutil,35,201,,,,,,0,
2008,7,Canadian Grand Prix,Honda,Jenson Button,Rubens Barrichello,28,141,11,7,0.0,2.0,0,0,0
2008,7,Canadian Grand Prix,Honda,Rubens Barrichello,Jenson Button,36,256,7,11,2.0,0.0,1,1,1
2008,7,Canadian Grand Prix,McLaren,Heikki Kovalainen,Lewis Hamilton,26,23,,,,,,0,
2008,7,Canadian Grand Prix,McLaren,Lewis Hamilton,Heikki Kovalainen,23,23,,,,,,1,
2008,7,Canadian Grand Prix,Red Bull,David Coulthard,Mark Webber,37,234,3,12,6.0,0.0,1,0,1
2008,7,Canadian Grand Prix,Red Bull,Mark Webber,David Coulthard,31,109,12,3,0.0,6.0,0,1,0
2008,7,Canadian Grand Prix,Renault,Fernando Alonso,Nelson Piquet Jr.,26,110,,,,,,1,
2008,7,Canadian Grand Prix,Renault,Nelson Piquet Jr.,Fernando Alonso,22,6,,,,,,0,
2008,7,Canadian Grand Prix,Toro Rosso,Sebastian Vettel,Sébastien Bourdais,20,14,8,13,1.0,0.0,1,,1
2008,7,Canadian Grand Prix,Toro Rosso,Sébastien Bourdais,Sebastian Vettel,29,6,13,8,0.0,1.0,0,,0
2008,7,Canadian Grand Prix,Toyota,Jarno Trulli,Timo Glock,33,187,6,4,3.0,5.0,0,0,0
2008,7,Canadian Grand Prix,Toyota,Timo Glock,Jarno Trulli,26,10,4,6,5.0,3.0,1,1,1
2008,7,Canadian Grand Prix,Williams,Kazuki Nakajima,Nico Rosberg,23,7,,,,,,0,
2008,7,Canadian Grand Prix,Williams,Nico Rosberg,Kazuki Nakajima,22,41,,,,,,1,
2008,8,French Grand Prix,BMW Sauber,Nick Heidfeld,Robert Kubica,31,139,13,5,0.0,4.0,0,0,0
2008,8,French Grand Prix,BMW Sauber,Robert Kubica,Nick Heidfeld,23,29,5,13,4.0,0.0,1,1,1
2008,8,French Grand Prix,Ferrari,Felipe Massa,Kimi Räikkönen,27,94,1,2,10.0,8.0,1,0,1
2008,8,French Grand Prix,Ferrari,Kimi Räikkönen,Felipe Massa,28,128,2,1,8.0,10.0,0,1,1
2008,8,French Grand Prix,Force India,Adrian Sutil,Giancarlo Fisichella,25,24,19,18,0.0,0.0,0,0,1
2008,8,French Grand Prix,Force India,Giancarlo Fisichella,Adrian Sutil,35,202,18,19,0.0,0.0,1,1,1
2008,8,French Grand Prix,Honda,Jenson Button,Rubens Barrichello,28,142,,,,,,1,
2008,8,French Grand Prix,Honda,Rubens Barrichello,Jenson Button,36,257,,,,,,0,
2008,8,French Grand Prix,McLaren,Heikki Kovalainen,Lewis Hamilton,26,24,4,10,5.0,0.0,1,0,1
2008,8,French Grand Prix,McLaren,Lewis Hamilton,Heikki Kovalainen,23,24,10,4,0.0,5.0,0,1,0
2008,8,French Grand Prix,Red Bull,David Coulthard,Mark Webber,37,235,9,6,0.0,3.0,0,0,0
2008,8,French Grand Prix,Red Bull,Mark Webber,David Coulthard,31,110,6,9,3.0,0.0,1,1,1
2008,8,French Grand Prix,Renault,Fernando Alonso,Nelson Piquet Jr.,26,111,8,7,1.0,2.0,0,1,1
2008,8,French Grand Prix,Renault,Nelson Piquet Jr.,Fernando Alonso,22,7,7,8,2.0,1.0,1,0,1
2008,8,French Grand Prix,Toro Rosso,Sebastian Vettel,Sébastien Bourdais,20,15,12,17,0.0,0.0,1,1,1
2008,8,French Grand Prix,Toro Rosso,Sébastien Bourdais,Sebastian Vettel,29,7,17,12,0.0,0.0,0,0,0
2008,8,French Grand Prix,Toyota,Jarno Trulli,Timo Glock,33,188,3,11,6.0,0.0,1,1,1
2008,8,French Grand Prix,Toyota,Timo Glock,Jarno Trulli,26,11,11,3,0.0,6.0,0,0,0
2008,8,French Grand Prix,Williams,Kazuki Nakajima,Nico Rosberg,23,8,15,16,0.0,0.0,1,0,1
2008,8,French Grand Prix,Williams,Nico Rosberg,Kazuki Nakajima,22,42,16,15,0.0,0.0,0,1,1
2008,9,British Grand Prix,BMW Sauber,Nick Heidfeld,Robert Kubica,31,140,,,,,,1,
2008,9,British Grand Prix,BMW Sauber,Robert Kubica,Nick Heidfeld,23,30,,,,,,0,
2008,9,British Grand Prix,Ferrari,Felipe Massa,Kimi Räikkönen,27,95,13,4,0.0,5.0,0,0,0
2008,9,British Grand Prix,Ferrari,Kimi Räikkönen,Felipe Massa,28,129,4,13,5.0,0.0,1,1,1
2008,9,British Grand Prix,Force India,Adrian Sutil,Giancarlo Fisichella,25,25,,,,,,1,
2008,9,British Grand Prix,Force India,Giancarlo Fisichella,Adrian Sutil,35,203,,,,,,0,
2008,9,British Grand Prix,Honda,Jenson Button,Rubens Barrichello,28,143,,,,,,0,
2008,9,British Grand Prix,Honda,Rubens Barrichello,Jenson Button,36,258,,,,,,1,
2008,9,British Grand Prix,McLaren,Heikki Kovalainen,Lewis Hamilton,26,25,5,1,4.0,10.0,0,1,0
2008,9,British Grand Prix,McLaren,Lewis Hamilton,Heikki Kovalainen,23,25,1,5,10.0,4.0,1,0,1
2008,9,British Grand Prix,Red Bull,David Coulthard,Mark Webber,37,236,,,,,,0,
2008,9,British Grand Prix,Red Bull,Mark Webber,David Coulthard,31,111,,,,,,1,
2008,9,British Grand Prix,Renault,Fernando Alonso,Nelson Piquet Jr.,26,112,,,,,,1,
2008,9,British Grand Prix,Renault,Nelson Piquet Jr.,Fernando Alonso,22,8,,,,,,0,
2008,9,British Grand Prix,Toro Rosso,Sebastian Vettel,Sébastien Bourdais,21,16,,,,,,1,
2008,9,British Grand Prix,Toro Rosso,Sébastien Bourdais,Sebastian Vettel,29,8,,,,,,0,
2008,9,British Grand Prix,Toyota,Jarno Trulli,Timo Glock,33,189,7,12,2.0,0.0,1,0,1
2008,9,British Grand Prix,Toyota,Timo Glock,Jarno Trulli,26,12,12,7,0.0,2.0,0,1,0
2008,9,British Grand Prix,Williams,Kazuki Nakajima,Nico Rosberg,23,9,8,9,1.0,0.0,1,1,1
2008,9,British Grand Prix,Williams,Nico Rosberg,Kazuki Nakajima,23,43,9,8,0.0,1.0,0,0,1
2008,10,German Grand Prix,BMW Sauber,Nick Heidfeld,Robert Kubica,31,141,4,7,5.0,2.0,1,0,1
2008,10,German Grand Prix,BMW Sauber,Robert Kubica,Nick Heidfeld,23,31,7,4,2.0,5.0,0,1,0
2008,10,German Grand Prix,Ferrari,Felipe Massa,Kimi Räikkönen,27,96,3,6,6.0,3.0,1,1,1
2008,10,German Grand Prix,Ferrari,Kimi Räikkönen,Felipe Massa,28,130,6,3,3.0,6.0,0,0,0
2008,10,German Grand Prix,Force India,Adrian Sutil,Giancarlo Fisichella,25,26,15,16,0.0,0.0,1,1,1
2008,10,German Grand Prix,Force India,Giancarlo Fisichella,Adrian Sutil,35,204,16,15,0.0,0.0,0,0,1
2008,10,German Grand Prix,Honda,Jenson Button,Rubens Barrichello,28,144,,,,,,1,
2008,10,German Grand Prix,Honda,Rubens Barrichello,Jenson Button,36,259,,,,,,0,
2008,10,German Grand Prix,McLaren,Heikki Kovalainen,Lewis Hamilton,26,26,5,1,4.0,10.0,0,0,0
2008,10,German Grand Prix,McLaren,Lewis Hamilton,Heikki Kovalainen,23,26,1,5,10.0,4.0,1,1,1
2008,10,German Grand Prix,Red Bull,David Coulthard,Mark Webber,37,237,,,,,,0,
2008,10,German Grand Prix,Red Bull,Mark Webber,David Coulthard,31,112,,,,,,1,
2008,10,German Grand Prix,Renault,Fernando Alonso,Nelson Piquet Jr.,26,113,11,2,0.0,8.0,0,1,0
2008,10,German Grand Prix,Renault,Nelson Piquet Jr.,Fernando Alonso,22,9,2,11,8.0,0.0,1,0,1
2008,10,German Grand Prix,Toro Rosso,Sebastian Vettel,Sébastien Bourdais,21,17,8,12,1.0,0.0,1,1,1
2008,10,German Grand Prix,Toro Rosso,Sébastien Bourdais,Sebastian Vettel,29,9,12,8,0.0,1.0,0,0,0
2008,10,German Grand Prix,Toyota,Jarno Trulli,Timo Glock,34,190,,,,,,1,
2008,10,German Grand Prix,Toyota,Timo Glock,Jarno Trulli,26,13,,,,,,0,
2008,10,German Grand Prix,Williams,Kazuki Nakajima,Nico Rosberg,23,10,14,10,0.0,0.0,0,0,0
2008,10,German Grand Prix,Williams,Nico Rosberg,Kazuki Nakajima,23,44,10,14,0.0,0.0,1,1,1
2008,11,Hungarian Grand Prix,BMW Sauber,Nick Heidfeld,Robert Kubica,31,142,10,8,0.0,1.0,0,0,0
2008,11,Hungarian Grand Prix,BMW Sauber,Robert Kubica,Nick Heidfeld,23,32,8,10,1.0,0.0,1,1,1
2008,11,Hungarian Grand Prix,Ferrari,Felipe Massa,Kimi Räikkönen,27,97,,,,,,1,
2008,11,Hungarian Grand Prix,Ferrari,Kimi Räikkönen,Felipe Massa,28,131,,,,,,0,
2008,11,Hungarian Grand Prix,Force India,Adrian Sutil,Giancarlo Fisichella,25,27,,,,,,0,
2008,11,Hungarian Grand Prix,Force India,Giancarlo Fisichella,Adrian Sutil,35,205,,,,,,1,
2008,11,Hungarian Grand Prix,Honda,Jenson Button,Rubens Barrichello,28,145,12,16,0.0,0.0,1,1,1
2008,11,Hungarian Grand Prix,Honda,Rubens Barrichello,Jenson Button,36,260,16,12,0.0,0.0,0,0,0
2008,11,Hungarian Grand Prix,McLaren,Heikki Kovalainen,Lewis Hamilton,26,27,1,5,10.0,4.0,1,0,1
2008,11,Hungarian Grand Prix,McLaren,Lewis Hamilton,Heikki Kovalainen,23,27,5,1,4.0,10.0,0,1,0
2008,11,Hungarian Grand Prix,Red Bull,David Coulthard,Mark Webber,37,238,11,9,0.0,0.0,0,0,0
2008,11,Hungarian Grand Prix,Red Bull,Mark Webber,David Coulthard,31,113,9,11,0.0,0.0,1,1,1
2008,11,Hungarian Grand Prix,Renault,Fernando Alonso,Nelson Piquet Jr.,27,114,4,6,5.0,3.0,1,1,1
2008,11,Hungarian Grand Prix,Renault,Nelson Piquet Jr.,Fernando Alonso,23,10,6,4,3.0,5.0,0,0,0
2008,11,Hungarian Grand Prix,Toro Rosso,Sebastian Vettel,Sébastien Bourdais,21,18,,,,,,1,
2008,11,Hungarian Grand Prix,Toro Rosso,Sébastien Bourdais,Sebastian Vettel,29,10,,,,,,0,
2008,11,Hungarian Grand Prix,Toyota,Jarno Trulli,Timo Glock,34,191,7,2,2.0,8.0,0,0,0
2008,11,Hungarian Grand Prix,Toyota,Timo Glock,Jarno Trulli,26,14,2,7,8.0,2.0,1,1,1
2008,11,Hungarian Grand Prix,Williams,Kazuki Nakajima,Nico Rosberg,23,11,13,14,0.0,0.0,1,0,1
2008,11,Hungarian Grand Prix,Williams,Nico Rosberg,Kazuki Nakajima,23,45,14,13,0.0,0.0,0,1,1
2008,12,European Grand Prix,BMW Sauber,Nick Heidfeld,Robert Kubica,31,143,9,3,0.0,6.0,0,0,0
2008,12,European Grand Prix,BMW Sauber,Robert Kubica,Nick Heidfeld,23,33,3,9,6.0,0.0,1,1,1
2008,12,European Grand Prix,Ferrari,Felipe Massa,Kimi Räikkönen,27,98,,,,,,1,
2008,12,European Grand Prix,Ferrari,Kimi Räikkönen,Felipe Massa,28,132,,,,,,0,
2008,12,European Grand Prix,Force India,Adrian Sutil,Giancarlo Fisichella,25,28,,,,,,0,
2008,12,European Grand Prix,Force India,Giancarlo Fisichella,Adrian Sutil,35,206,,,,,,1,
2008,12,European Grand Prix,Honda,Jenson Button,Rubens Barrichello,28,146,13,16,0.0,0.0,1,1,1
2008,12,European Grand Prix,Honda,Rubens Barrichello,Jenson Button,36,261,16,13,0.0,0.0,0,0,0
2008,12,European Grand Prix,McLaren,Heikki Kovalainen,Lewis Hamilton,26,28,4,2,5.0,8.0,0,0,0
2008,12,European Grand Prix,McLaren,Lewis Hamilton,Heikki Kovalainen,23,28,2,4,8.0,5.0,1,1,1
2008,12,European Grand Prix,Red Bull,David Coulthard,Mark Webber,37,239,17,12,0.0,0.0,0,0,0
2008,12,European Grand Prix,Red Bull,Mark Webber,David Coulthard,31,114,12,17,0.0,0.0,1,1,1
2008,12,European Grand Prix,Renault,Fernando Alonso,Nelson Piquet Jr.,27,115,,,,,,1,
2008,12,European Grand Prix,Renault,Nelson Piquet Jr.,Fernando Alonso,23,11,,,,,,0,
2008,12,European Grand Prix,Toro Rosso,Sebastian Vettel,Sébastien Bourdais,21,19,6,10,3.0,0.0,1,1,1
2008,12,European Grand Prix,Toro Rosso,Sébastien Bourdais,Sebastian Vettel,29,11,10,6,0.0,3.0,0,0,0
2008,12,European Grand Prix,Toyota,Jarno Trulli,Timo Glock,34,192,5,7,4.0,2.0,1,1,1
2008,12,European Grand Prix,Toyota,Timo Glock,Jarno Trulli,26,15,7,5,2.0,4.0,0,0,0
2008,12,European Grand Prix,Williams,Kazuki Nakajima,Nico Rosberg,23,12,15,8,0.0,1.0,0,0,0
2008,12,European Grand Prix,Williams,Nico Rosberg,Kazuki Nakajima,23,46,8,15,1.0,0.0,1,1,1
2008,13,Belgian Grand Prix,BMW Sauber,Nick Heidfeld,Robert Kubica,31,144,2,6,8.0,3.0,1,1,1
2008,13,Belgian Grand Prix,BMW Sauber,Robert Kubica,Nick Heidfeld,23,34,6,2,3.0,8.0,0,0,0
2008,13,Belgian Grand Prix,Ferrari,Felipe Massa,Kimi Räikkönen,27,99,,,,,,1,
2008,13,Belgian Grand Prix,Ferrari,Kimi Räikkönen,Felipe Massa,28,133,,,,,,0,
2008,13,Belgian Grand Prix,Force India,Adrian Sutil,Giancarlo Fisichella,25,29,13,17,0.0,0.0,1,1,1
2008,13,Belgian Grand Prix,Force India,Giancarlo Fisichella,Adrian Sutil,35,207,17,13,0.0,0.0,0,0,0
2008,13,Belgian Grand Prix,Honda,Jenson Button,Rubens Barrichello,28,147,,,,,,0,
2008,13,Belgian Grand Prix,Honda,Rubens Barrichello,Jenson Button,36,262,,,,,,1,
2008,13,Belgian Grand Prix,McLaren,Heikki Kovalainen,Lewis Hamilton,26,29,,,,,,0,
2008,13,Belgian Grand Prix,McLaren,Lewis Hamilton,Heikki Kovalainen,23,29,,,,,,1,
2008,13,Belgian Grand Prix,Red Bull,David Coulthard,Mark Webber,37,240,11,8,0.0,1.0,0,0,0
2008,13,Belgian Grand Prix,Red Bull,Mark Webber,David Coulthard,32,115,8,11,1.0,0.0,1,1,1
2008,13,Belgian Grand Prix,Renault,Fernando Alonso,Nelson Piquet Jr.,27,116,,,,,,1,
2008,13,Belgian Grand Prix,Renault,Nelson Piquet Jr.,Fernando Alonso,23,12,,,,,,0,
2008,13,Belgian Grand Prix,Toro Rosso,Sebastian Vettel,Sébastien Bourdais,21,20,5,7,4.0,2.0,1,0,1
2008,13,Belgian Grand Prix,Toro Rosso,Sébastien Bourdais,Sebastian Vettel,29,12,7,5,2.0,4.0,0,1,0
2008,13,Belgian Grand Prix,Toyota,Jarno Trulli,Timo Glock,34,193,16,9,0.0,0.0,0,1,0
2008,13,Belgian Grand Prix,Toyota,Timo Glock,Jarno Trulli,26,16,9,16,0.0,0.0,1,0,1
2008,13,Belgian Grand Prix,Williams,Kazuki Nakajima,Nico Rosberg,23,13,14,12,0.0,0.0,0,0,0
2008,13,Belgian Grand Prix,Williams,Nico Rosberg,Kazuki Nakajima,23,47,12,14,0.0,0.0,1,1,1
2008,14,Italian Grand Prix,BMW Sauber,Nick Heidfeld,Robert Kubica,31,145,5,3,4.0,6.0,0,1,0
2008,14,Italian Grand Prix,BMW Sauber,Robert Kubica,Nick Heidfeld,23,35,3,5,6.0,4.0,1,0,1
2008,14,Italian Grand Prix,Ferrari,Felipe Massa,Kimi Räikkönen,27,100,6,9,3.0,0.0,1,1,1
2008,14,Italian Grand Prix,Ferrari,Kimi Räikkönen,Felipe Massa,28,134,9,6,0.0,3.0,0,0,0
2008,14,Italian Grand Prix,Force India,Adrian Sutil,Giancarlo Fisichella,25,30,,,,,,0,
2008,14,Italian Grand Prix,Force India,Giancarlo Fisichella,Adrian Sutil,35,208,,,,,,1,
2008,14,Italian Grand Prix,Honda,Jenson Button,Rubens Barrichello,28,148,15,17,0.0,0.0,1,0,1
2008,14,Italian Grand Prix,Honda,Rubens Barrichello,Jenson Button,36,263,17,15,0.0,0.0,0,1,0
2008,14,Italian Grand Prix,McLaren,Heikki Kovalainen,Lewis Hamilton,26,30,2,7,8.0,2.0,1,1,1
2008,14,Italian Grand Prix,McLaren,Lewis Hamilton,Heikki Kovalainen,23,30,7,2,2.0,8.0,0,0,0
2008,14,Italian Grand Prix,Red Bull,David Coulthard,Mark Webber,37,241,16,8,0.0,1.0,0,0,0
2008,14,Italian Grand Prix,Red Bull,Mark Webber,David Coulthard,32,116,8,16,1.0,0.0,1,1,1
2008,14,Italian Grand Prix,Renault,Fernando Alonso,Nelson Piquet Jr.,27,117,4,10,5.0,0.0,1,1,1
2008,14,Italian Grand Prix,Renault,Nelson Piquet Jr.,Fernando Alonso,23,13,10,4,0.0,5.0,0,0,0
2008,14,Italian Grand Prix,Toro Rosso,Sebastian Vettel,Sébastien Bourdais,21,21,1,18,10.0,0.0,1,1,1
2008,14,Italian Grand Prix,Toro Rosso,Sébastien Bourdais,Sebastian Vettel,29,13,18,1,0.0,10.0,0,0,0
2008,14,Italian Grand Prix,Toyota,Jarno Trulli,Timo Glock,34,194,13,11,0.0,0.0,0,1,0
2008,14,Italian Grand Prix,Toyota,Timo Glock,Jarno Trulli,26,17,11,13,0.0,0.0,1,0,1
2008,14,Italian Grand Prix,Williams,Kazuki Nakajima,Nico Rosberg,23,14,12,14,0.0,0.0,1,0,1
2008,14,Italian Grand Prix,Williams,Nico Rosberg,Kazuki Nakajima,23,48,14,12,0.0,0.0,0,1,0
2008,15,Singapore Grand Prix,BMW Sauber,Nick Heidfeld,Robert Kubica,31,146,6,11,3.0,0.0,1,0,1
2008,15,Singapore Grand Prix,BMW Sauber,Robert Kubica,Nick Heidfeld,23,36,11,6,0.0,3.0,0,1,0
2008,15,Singapore Grand Prix,Ferrari,Felipe Massa,Kimi Räikkönen,27,101,,,,,,1,
2008,15,Singapore Grand Prix,Ferrari,Kimi Räikkönen,Felipe Massa,28,135,,,,,,0,
2008,15,Singapore Grand Prix,Honda,Jenson Button,Rubens Barrichello,28,149,,,,,,1,
2008,15,Singapore Grand Prix,Honda,Rubens Barrichello,Jenson Button,36,264,,,,,,0,
2008,15,Singapore Grand Prix,McLaren,Heikki Kovalainen,Lewis Hamilton,26,31,10,3,0.0,6.0,0,0,0
2008,15,Singapore Grand Prix,McLaren,Lewis Hamilton,Heikki Kovalainen,23,31,3,10,6.0,0.0,1,1,1
2008,15,Singapore Grand Prix,Red Bull,David Coulthard,Mark Webber,37,242,,,,,,0,
2008,15,Singapore Grand Prix,Red Bull,Mark Webber,David Coulthard,32,117,,,,,,1,
2008,15,Singapore Grand Prix,Renault,Fernando Alonso,Nelson Piquet Jr.,27,118,,,,,,1,
2008,15,Singapore Grand Prix,Renault,Nelson Piquet Jr.,Fernando Alonso,23,14,,,,,,0,
2008,15,Singapore Grand Prix,Toro Rosso,Sebastian Vettel,Sébastien Bourdais,21,22,5,12,4.0,0.0,1,1,1
2008,15,Singapore Grand Prix,Toro Rosso,Sébastien Bourdais,Sebastian Vettel,29,14,12,5,0.0,4.0,0,0,0
2008,15,Singapore Grand Prix,Toyota,Jarno Trulli,Timo Glock,34,195,,,,,,0,
2008,15,Singapore Grand Prix,Toyota,Timo Glock,Jarno Trulli,26,18,,,,,,1,
2008,15,Singapore Grand Prix,Williams,Kazuki Nakajima,Nico Rosberg,23,15,8,2,1.0,8.0,0,0,0
2008,15,Singapore Grand Prix,Williams,Nico Rosberg,Kazuki Nakajima,23,49,2,8,8.0,1.0,1,1,1
2008,16,Japanese Grand Prix,BMW Sauber,Nick Heidfeld,Robert Kubica,31,147,9,2,0.0,8.0,0,0,0
2008,16,Japanese Grand Prix,BMW Sauber,Robert Kubica,Nick Heidfeld,23,37,2,9,8.0,0.0,1,1,1
2008,16,Japanese Grand Prix,Ferrari,Felipe Massa,Kimi Räikkönen,27,102,7,3,2.0,6.0,0,0,0
2008,16,Japanese Grand Prix,Ferrari,Kimi Räikkönen,Felipe Massa,28,136,3,7,6.0,2.0,1,1,1
2008,16,Japanese Grand Prix,Force India,Adrian Sutil,Giancarlo Fisichella,25,32,,,,,,1,
2008,16,Japanese Grand Prix,Force India,Giancarlo Fisichella,Adrian Sutil,35,210,,,,,,0,
2008,16,Japanese Grand Prix,Honda,Jenson Button,Rubens Barrichello,28,150,14,13,0.0,0.0,0,0,1
2008,16,Japanese Grand Prix,Honda,Rubens Barrichello,Jenson Button,36,265,13,14,0.0,0.0,1,1,1
2008,16,Japanese Grand Prix,McLaren,Heikki Kovalainen,Lewis Hamilton,26,32,,,,,,0,
2008,16,Japanese Grand Prix,McLaren,Lewis Hamilton,Heikki Kovalainen,23,32,,,,,,1,
2008,16,Japanese Grand Prix,Red Bull,David Coulthard,Mark Webber,37,243,,,,,,1,
2008,16,Japanese Grand Prix,Red Bull,Mark Webber,David Coulthard,32,118,,,,,,0,
2008,16,Japanese Grand Prix,Renault,Fernando Alonso,Nelson Piquet Jr.,27,119,1,4,10.0,5.0,1,1,1
2008,16,Japanese Grand Prix,Renault,Nelson Piquet Jr.,Fernando Alonso,23,15,4,1,5.0,10.0,0,0,0
2008,16,Japanese Grand Prix,Toro Rosso,Sebastian Vettel,Sébastien Bourdais,21,23,6,10,3.0,0.0,1,1,1
2008,16,Japanese Grand Prix,Toro Rosso,Sébastien Bourdais,Sebastian Vettel,29,15,10,6,0.0,3.0,0,0,0
2008,16,Japanese Grand Prix,Toyota,Jarno Trulli,Timo Glock,34,196,,,,,,1,
2008,16,Japanese Grand Prix,Toyota,Timo Glock,Jarno Trulli,26,19,,,,,,0,
2008,16,Japanese Grand Prix,Williams,Kazuki Nakajima,Nico Rosberg,23,16,15,11,0.0,0.0,0,1,0
2008,16,Japanese Grand Prix,Williams,Nico Rosberg,Kazuki Nakajima,23,50,11,15,0.0,0.0,1,0,1
2008,17,Chinese Grand Prix,BMW Sauber,Nick Heidfeld,Robert Kubica,31,148,5,6,4.0,3.0,1,1,1
2008,17,Chinese Grand Prix,BMW Sauber,Robert Kubica,Nick Heidfeld,23,38,6,5,3.0,4.0,0,0,1
2008,17,Chinese Grand Prix,Ferrari,Felipe Massa,Kimi Räikkönen,27,103,2,3,8.0,6.0,1,0,1
2008,17,Chinese Grand Prix,Ferrari,Kimi Räikkönen,Felipe Massa,29,137,3,2,6.0,8.0,0,1,1
2008,17,Chinese Grand Prix,Force India,Adrian Sutil,Giancarlo Fisichella,25,33,,,,,,1,
2008,17,Chinese Grand Prix,Force India,Giancarlo Fisichella,Adrian Sutil,35,211,,,,,,0,
2008,17,Chinese Grand Prix,Honda,Jenson Button,Rubens Barrichello,28,151,16,11,0.0,0.0,0,0,0
2008,17,Chinese Grand Prix,Honda,Rubens Barrichello,Jenson Button,36,266,11,16,0.0,0.0,1,1,1
2008,17,Chinese Grand Prix,McLaren,Heikki Kovalainen,Lewis Hamilton,27,33,,,,,,0,
2008,17,Chinese Grand Prix,McLaren,Lewis Hamilton,Heikki Kovalainen,23,33,,,,,,1,
2008,17,Chinese Grand Prix,Red Bull,David Coulthard,Mark Webber,37,244,10,14,0.0,0.0,1,0,1
2008,17,Chinese Grand Prix,Red Bull,Mark Webber,David Coulthard,32,119,14,10,0.0,0.0,0,1,0
2008,17,Chinese Grand Prix,Renault,Fernando Alonso,Nelson Piquet Jr.,27,120,4,8,5.0,1.0,1,1,1
2008,17,Chinese Grand Prix,Renault,Nelson Piquet Jr.,Fernando Alonso,23,16,8,4,1.0,5.0,0,0,0
2008,17,Chinese Grand Prix,Toro Rosso,Sebastian Vettel,Sébastien Bourdais,21,24,9,13,0.0,0.0,1,1,1
2008,17,Chinese Grand Prix,Toro Rosso,Sébastien Bourdais,Sebastian Vettel,29,16,13,9,0.0,0.0,0,0,0
2008,17,Chinese Grand Prix,Toyota,Jarno Trulli,Timo Glock,34,197,,,,,,1,
2008,17,Chinese Grand Prix,Toyota,Timo Glock,Jarno Trulli,26,20,,,,,,0,
2008,17,Chinese Grand Prix,Williams,Kazuki Nakajima,Nico Rosberg,23,17,12,15,0.0,0.0,1,0,1
2008,17,Chinese Grand Prix,Williams,Nico Rosberg,Kazuki Nakajima,23,51,15,12,0.0,0.0,0,1,0
2008,18,Brazilian Grand Prix,BMW Sauber,Nick Heidfeld,Robert Kubica,31,149,10,11,0.0,0.0,1,1,1
2008,18,Brazilian Grand Prix,BMW Sauber,Robert Kubica,Nick Heidfeld,23,39,11,10,0.0,0.0,0,0,1
2008,18,Brazilian Grand Prix,Ferrari,Felipe Massa,Kimi Räikkönen,27,104,1,3,10.0,6.0,1,1,1
2008,18,Brazilian Grand Prix,Ferrari,Kimi Räikkönen,Felipe Massa,29,138,3,1,6.0,10.0,0,0,0
2008,18,Brazilian Grand Prix,Force India,Adrian Sutil,Giancarlo Fisichella,25,34,16,18,0.0,0.0,1,0,1
2008,18,Brazilian Grand Prix,Force India,Giancarlo Fisichella,Adrian Sutil,35,212,18,16,0.0,0.0,0,1,0
2008,18,Brazilian Grand Prix,Honda,Jenson Button,Rubens Barrichello,28,152,13,15,0.0,0.0,1,0,1
2008,18,Brazilian Grand Prix,Honda,Rubens Barrichello,Jenson Button,36,267,15,13,0.0,0.0,0,1,0
2008,18,Brazilian Grand Prix,McLaren,Heikki Kovalainen,Lewis Hamilton,27,34,7,5,2.0,4.0,0,0,0
2008,18,Brazilian Grand Prix,McLaren,Lewis Hamilton,Heikki Kovalainen,23,34,5,7,4.0,2.0,1,1,1
2008,18,Brazilian Grand Prix,Red Bull,David Coulthard,Mark Webber,37,245,,,,,,0,
2008,18,Brazilian Grand Prix,Red Bull,Mark Webber,David Coulthard,32,120,,,,,,1,
2008,18,Brazilian Grand Prix,Renault,Fernando Alonso,Nelson Piquet Jr.,27,121,,,,,,1,
2008,18,Brazilian Grand Prix,Renault,Nelson Piquet Jr.,Fernando Alonso,23,17,,,,,,0,
2008,18,Brazilian Grand Prix,Toro Rosso,Sebastian Vettel,Sébastien Bourdais,21,25,4,14,5.0,0.0,1,1,1
2008,18,Brazilian Grand Prix,Toro Rosso,Sébastien Bourdais,Sebastian Vettel,29,17,14,4,0.0,5.0,0,0,0
2008,18,Brazilian Grand Prix,Toyota,Jarno Trulli,Timo Glock,34,198,8,6,1.0,3.0,0,1,0
2008,18,Brazilian Grand Prix,Toyota,Timo Glock,Jarno Trulli,26,21,6,8,3.0,1.0,1,0,1
2008,18,Brazilian Grand Prix,Williams,Kazuki Nakajima,Nico Rosberg,23,18,17,12,0.0,0.0,0,1,0
2008,18,Brazilian Grand Prix,Williams,Nico Rosberg,Kazuki Nakajima,23,52,12,17,0.0,0.0,1,0,1
2009,1,Australian Grand Prix,BMW Sauber,Nick Heidfeld,Robert Kubica,31,150,,,,,,0,
2009,1,Australian Grand Prix,BMW Sauber,Robert Kubica,Nick Heidfeld,24,40,,,,,,1,
2009,1,Australian Grand Prix,Brawn,Jenson Button,Rubens Barrichello,29,153,1,2,10.0,8.0,1,1,1
2009,1,Australian Grand Prix,Brawn,Rubens Barrichello,Jenson Button,36,268,2,1,8.0,10.0,0,0,1
2009,1,Australian Grand Prix,Ferrari,Felipe Massa,Kimi Räikkönen,27,105,,,,,,1,
2009,1,Australian Grand Prix,Ferrari,Kimi Räikkönen,Felipe Massa,29,139,,,,,,0,
2009,1,Australian Grand Prix,Force India,Adrian Sutil,Giancarlo Fisichella,26,35,9,11,0.0,0.0,1,0,1
2009,1,Australian Grand Prix,Force India,Giancarlo Fisichella,Adrian Sutil,36,213,11,9,0.0,0.0,0,1,0
2009,1,Australian Grand Prix,McLaren,Heikki Kovalainen,Lewis Hamilton,27,35,,,,,,1,
2009,1,Australian Grand Prix,McLaren,Lewis Hamilton,Heikki Kovalainen,24,35,,,,,,0,
2009,1,Australian Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,32,121,,,,,,0,
2009,1,Australian Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,21,26,,,,,,1,
2009,1,Australian Grand Prix,Renault,Fernando Alonso,Nelson Piquet Jr.,27,122,,,,,,1,
2009,1,Australian Grand Prix,Renault,Nelson Piquet Jr.,Fernando Alonso,23,18,,,,,,0,
2009,1,Australian Grand Prix,Toro Rosso,Sébastien Bourdais,Sébastien Buemi,30,18,8,7,1.0,2.0,0,0,1
2009,1,Australian Grand Prix,Toro Rosso,Sébastien Buemi,Sébastien Bourdais,20,0,7,8,2.0,1.0,1,1,1
2009,1,Australian Grand Prix,Toyota,Jarno Trulli,Timo Glock,34,199,3,4,6.0,5.0,1,0,1
2009,1,Australian Grand Prix,Toyota,Timo Glock,Jarno Trulli,27,22,4,3,5.0,6.0,0,1,1
2009,1,Australian Grand Prix,Williams,Kazuki Nakajima,Nico Rosberg,24,19,,,,,,0,
2009,1,Australian Grand Prix,Williams,Nico Rosberg,Kazuki Nakajima,23,53,,,,,,1,
2009,2,Malaysian Grand Prix,BMW Sauber,Nick Heidfeld,Robert Kubica,31,151,,,,,,0,
2009,2,Malaysian Grand Prix,BMW Sauber,Robert Kubica,Nick Heidfeld,24,41,,,,,,1,
2009,2,Malaysian Grand Prix,Brawn,Jenson Button,Rubens Barrichello,29,154,1,5,5.0,2.0,1,1,1
2009,2,Malaysian Grand Prix,Brawn,Rubens Barrichello,Jenson Button,36,269,5,1,2.0,5.0,0,0,0
2009,2,Malaysian Grand Prix,Ferrari,Felipe Massa,Kimi Räikkönen,27,106,9,14,0.0,0.0,1,0,1
2009,2,Malaysian Grand Prix,Ferrari,Kimi Räikkönen,Felipe Massa,29,140,14,9,0.0,0.0,0,1,0
2009,2,Malaysian Grand Prix,Force India,Adrian Sutil,Giancarlo Fisichella,26,36,,,,,,0,
2009,2,Malaysian Grand Prix,Force India,Giancarlo Fisichella,Adrian Sutil,36,214,,,,,,1,
2009,2,Malaysian Grand Prix,McLaren,Heikki Kovalainen,Lewis Hamilton,27,36,,,,,,0,
2009,2,Malaysian Grand Prix,McLaren,Lewis Hamilton,Heikki Kovalainen,24,36,,,,,,1,
2009,2,Malaysian Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,32,122,,,,,,0,
2009,2,Malaysian Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,21,27,,,,,,1,
2009,2,Malaysian Grand Prix,Renault,Fernando Alonso,Nelson Piquet Jr.,27,123,11,13,0.0,0.0,1,1,1
2009,2,Malaysian Grand Prix,Renault,Nelson Piquet Jr.,Fernando Alonso,23,19,13,11,0.0,0.0,0,0,0
2009,2,Malaysian Grand Prix,Toro Rosso,Sébastien Bourdais,Sébastien Buemi,30,19,,,,,,1,
2009,2,Malaysian Grand Prix,Toro Rosso,Sébastien Buemi,Sébastien Bourdais,20,1,,,,,,0,
2009,2,Malaysian Grand Prix,Toyota,Jarno Trulli,Timo Glock,34,200,4,3,2.5,3.0,0,1,1
2009,2,Malaysian Grand Prix,Toyota,Timo Glock,Jarno Trulli,27,23,3,4,3.0,2.5,1,0,1
2009,2,Malaysian Grand Prix,Williams,Kazuki Nakajima,Nico Rosberg,24,20,12,8,0.0,0.5,0,0,0
2009,2,Malaysian Grand Prix,Williams,Nico Rosberg,Kazuki Nakajima,23,54,8,12,0.5,0.0,1,1,1
2009,3,Chinese Grand Prix,BMW Sauber,Nick Heidfeld,Robert Kubica,31,152,12,13,0.0,0.0,1,1,1
2009,3,Chinese Grand Prix,BMW Sauber,Robert Kubica,Nick Heidfeld,24,42,13,12,0.0,0.0,0,0,1
2009,3,Chinese Grand Prix,Brawn,Jenson Button,Rubens Barrichello,29,155,3,4,6.0,5.0,1,0,1
2009,3,Chinese Grand Prix,Brawn,Rubens Barrichello,Jenson Button,36,270,4,3,5.0,6.0,0,1,1
2009,3,Chinese Grand Prix,Ferrari,Felipe Massa,Kimi Räikkönen,27,107,,,,,,0,
2009,3,Chinese Grand Prix,Ferrari,Kimi Räikkönen,Felipe Massa,29,141,,,,,,1,
2009,3,Chinese Grand Prix,Force India,Adrian Sutil,Giancarlo Fisichella,26,37,,,,,,1,
2009,3,Chinese Grand Prix,Force India,Giancarlo Fisichella,Adrian Sutil,36,215,,,,,,0,
2009,3,Chinese Grand Prix,McLaren,Heikki Kovalainen,Lewis Hamilton,27,37,5,6,4.0,3.0,1,0,1
2009,3,Chinese Grand Prix,McLaren,Lewis Hamilton,Heikki Kovalainen,24,37,6,5,3.0,4.0,0,1,1
2009,3,Chinese Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,32,123,2,1,8.0,10.0,0,0,1
2009,3,Chinese Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,21,28,1,2,10.0,8.0,1,1,1
2009,3,Chinese Grand Prix,Renault,Fernando Alonso,Nelson Piquet Jr.,27,124,9,16,0.0,0.0,1,1,1
2009,3,Chinese Grand Prix,Renault,Nelson Piquet Jr.,Fernando Alonso,23,20,16,9,0.0,0.0,0,0,0
2009,3,Chinese Grand Prix,Toro Rosso,Sébastien Bourdais,Sébastien Buemi,30,20,11,8,0.0,1.0,0,0,0
2009,3,Chinese Grand Prix,Toro Rosso,Sébastien Buemi,Sébastien Bourdais,20,2,8,11,1.0,0.0,1,1,1
2009,3,Chinese Grand Prix,Toyota,Jarno Trulli,Timo Glock,34,201,,,,,,1,
2009,3,Chinese Grand Prix,Toyota,Timo Glock,Jarno Trulli,27,24,,,,,,0,
2009,3,Chinese Grand Prix,Williams,Kazuki Nakajima,Nico Rosberg,24,21,,,,,,0,
2009,3,Chinese Grand Prix,Williams,Nico Rosberg,Kazuki Nakajima,23,55,,,,,,1,
2009,4,Bahrain Grand Prix,BMW Sauber,Nick Heidfeld,Robert Kubica,31,153,19,18,0.0,0.0,0,0,1
2009,4,Bahrain Grand Prix,BMW Sauber,Robert Kubica,Nick Heidfeld,24,43,18,19,0.0,0.0,1,1,1
2009,4,Bahrain Grand Prix,Brawn,Jenson Button,Rubens Barrichello,29,156,1,5,10.0,4.0,1,1,1
2009,4,Bahrain Grand Prix,Brawn,Rubens Barrichello,Jenson Button,36,271,5,1,4.0,10.0,0,0,0
2009,4,Bahrain Grand Prix,Ferrari,Felipe Massa,Kimi Räikkönen,28,108,14,6,0.0,3.0,0,1,0
2009,4,Bahrain Grand Prix,Ferrari,Kimi Räikkönen,Felipe Massa,29,142,6,14,3.0,0.0,1,0,1
2009,4,Bahrain Grand Prix,Force India,Adrian Sutil,Giancarlo Fisichella,26,38,16,15,0.0,0.0,0,1,1
2009,4,Bahrain Grand Prix,Force India,Giancarlo Fisichella,Adrian Sutil,36,216,15,16,0.0,0.0,1,0,1
2009,4,Bahrain Grand Prix,McLaren,Heikki Kovalainen,Lewis Hamilton,27,38,12,4,0.0,5.0,0,0,0
2009,4,Bahrain Grand Prix,McLaren,Lewis Hamilton,Heikki Kovalainen,24,38,4,12,5.0,0.0,1,1,1
2009,4,Bahrain Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,32,124,11,2,0.0,8.0,0,0,0
2009,4,Bahrain Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,21,29,2,11,8.0,0.0,1,1,1
2009,4,Bahrain Grand Prix,Renault,Fernando Alonso,Nelson Piquet Jr.,27,125,8,10,1.0,0.0,1,1,1
2009,4,Bahrain Grand Prix,Renault,Nelson Piquet Jr.,Fernando Alonso,23,21,10,8,0.0,1.0,0,0,0
2009,4,Bahrain Grand Prix,Toro Rosso,Sébastien Bourdais,Sébastien Buemi,30,21,13,17,0.0,0.0,1,0,1
2009,4,Bahrain Grand Prix,Toro Rosso,Sébastien Buemi,Sébastien Bourdais,20,3,17,13,0.0,0.0,0,1,0
2009,4,Bahrain Grand Prix,Toyota,Jarno Trulli,Timo Glock,34,202,3,7,6.0,2.0,1,1,1
2009,4,Bahrain Grand Prix,Toyota,Timo Glock,Jarno Trulli,27,25,7,3,2.0,6.0,0,0,0
2009,4,Bahrain Grand Prix,Williams,Kazuki Nakajima,Nico Rosberg,24,22,,,,,,0,
2009,4,Bahrain Grand Prix,Williams,Nico Rosberg,Kazuki Nakajima,23,56,,,,,,1,
2009,5,Spanish Grand Prix,BMW Sauber,Nick Heidfeld,Robert Kubica,32,154,7,11,2.0,0.0,1,0,1
2009,5,Spanish Grand Prix,BMW Sauber,Robert Kubica,Nick Heidfeld,24,44,11,7,0.0,2.0,0,1,0
2009,5,Spanish Grand Prix,Brawn,Jenson Button,Rubens Barrichello,29,157,1,2,10.0,8.0,1,1,1
2009,5,Spanish Grand Prix,Brawn,Rubens Barrichello,Jenson Button,36,272,2,1,8.0,10.0,0,0,1
2009,5,Spanish Grand Prix,Ferrari,Felipe Massa,Kimi Räikkönen,28,109,,,,,,1,
2009,5,Spanish Grand Prix,Ferrari,Kimi Räikkönen,Felipe Massa,29,143,,,,,,0,
2009,5,Spanish Grand Prix,Force India,Adrian Sutil,Giancarlo Fisichella,26,39,,,,,,1,
2009,5,Spanish Grand Prix,Force India,Giancarlo Fisichella,Adrian Sutil,36,217,,,,,,0,
2009,5,Spanish Grand Prix,McLaren,Heikki Kovalainen,Lewis Hamilton,27,39,,,,,,0,
2009,5,Spanish Grand Prix,McLaren,Lewis Hamilton,Heikki Kovalainen,24,39,,,,,,1,
2009,5,Spanish Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,32,125,3,4,6.0,5.0,1,0,1
2009,5,Spanish Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,21,30,4,3,5.0,6.0,0,1,1
2009,5,Spanish Grand Prix,Renault,Fernando Alonso,Nelson Piquet Jr.,27,126,5,12,4.0,0.0,1,1,1
2009,5,Spanish Grand Prix,Renault,Nelson Piquet Jr.,Fernando Alonso,23,22,12,5,0.0,4.0,0,0,0
2009,5,Spanish Grand Prix,Toro Rosso,Sébastien Bourdais,Sébastien Buemi,30,22,,,,,,0,
2009,5,Spanish Grand Prix,Toro Rosso,Sébastien Buemi,Sébastien Bourdais,20,4,,,,,,1,
2009,5,Spanish Grand Prix,Toyota,Jarno Trulli,Timo Glock,34,203,,,,,,0,
2009,5,Spanish Grand Prix,Toyota,Timo Glock,Jarno Trulli,27,26,,,,,,1,
2009,5,Spanish Grand Prix,Williams,Kazuki Nakajima,Nico Rosberg,24,23,13,8,0.0,1.0,0,0,0
2009,5,Spanish Grand Prix,Williams,Nico Rosberg,Kazuki Nakajima,23,57,8,13,1.0,0.0,1,1,1
2009,6,Monaco Grand Prix,BMW Sauber,Nick Heidfeld,Robert Kubica,32,155,,,,,,1,
2009,6,Monaco Grand Prix,BMW Sauber,Robert Kubica,Nick Heidfeld,24,45,,,,,,0,
2009,6,Monaco Grand Prix,Brawn,Jenson Button,Rubens Barrichello,29,158,1,2,10.0,8.0,1,1,1
2009,6,Monaco Grand Prix,Brawn,Rubens Barrichello,Jenson Button,37,273,2,1,8.0,10.0,0,0,1
2009,6,Monaco Grand Prix,Ferrari,Felipe Massa,Kimi Räikkönen,28,110,4,3,5.0,6.0,0,0,1
2009,6,Monaco Grand Prix,Ferrari,Kimi Räikkönen,Felipe Massa,29,144,3,4,6.0,5.0,1,1,1
2009,6,Monaco Grand Prix,Force India,Adrian Sutil,Giancarlo Fisichella,26,40,14,9,0.0,0.0,0,0,0
2009,6,Monaco Grand Prix,Force India,Giancarlo Fisichella,Adrian Sutil,36,218,9,14,0.0,0.0,1,1,1
2009,6,Monaco Grand Prix,McLaren,Heikki Kovalainen,Lewis Hamilton,27,40,,,,,,1,
2009,6,Monaco Grand Prix,McLaren,Lewis Hamilton,Heikki Kovalainen,24,40,,,,,,0,
2009,6,Monaco Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,32,126,,,,,,0,
2009,6,Monaco Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,21,31,,,,,,1,
2009,6,Monaco Grand Prix,Renault,Fernando Alonso,Nelson Piquet Jr.,27,127,,,,,,1,
2009,6,Monaco Grand Prix,Renault,Nelson Piquet Jr.,Fernando Alonso,23,23,,,,,,0,
2009,6,Monaco Grand Prix,Toro Rosso,Sébastien Bourdais,Sébastien Buemi,30,23,,,,,,0,
2009,6,Monaco Grand Prix,Toro Rosso,Sébastien Buemi,Sébastien Bourdais,20,5,,,,,,1,
2009,6,Monaco Grand Prix,Toyota,Jarno Trulli,Timo Glock,34,204,13,10,0.0,0.0,0,1,0
2009,6,Monaco Grand Prix,Toyota,Timo Glock,Jarno Trulli,27,27,10,13,0.0,0.0,1,0,1
2009,6,Monaco Grand Prix,Williams,Kazuki Nakajima,Nico Rosberg,24,24,,,,,,0,
2009,6,Monaco Grand Prix,Williams,Nico Rosberg,Kazuki Nakajima,23,58,,,,,,1,
2009,7,Turkish Grand Prix,BMW Sauber,Nick Heidfeld,Robert Kubica,32,156,11,7,0.0,2.0,0,0,0
2009,7,Turkish Grand Prix,BMW Sauber,Robert Kubica,Nick Heidfeld,24,46,7,11,2.0,0.0,1,1,1
2009,7,Turkish Grand Prix,Brawn,Jenson Button,Rubens Barrichello,29,159,,,,,,1,
2009,7,Turkish Grand Prix,Brawn,Rubens Barrichello,Jenson Button,37,274,,,,,,0,
2009,7,Turkish Grand Prix,Ferrari,Felipe Massa,Kimi Räikkönen,28,111,6,9,3.0,0.0,1,0,1
2009,7,Turkish Grand Prix,Ferrari,Kimi Räikkönen,Felipe Massa,29,145,9,6,0.0,3.0,0,1,0
2009,7,Turkish Grand Prix,Force India,Adrian Sutil,Giancarlo Fisichella,26,41,,,,,,1,
2009,7,Turkish Grand Prix,Force India,Giancarlo Fisichella,Adrian Sutil,36,219,,,,,,0,
2009,7,Turkish Grand Prix,McLaren,Heikki Kovalainen,Lewis Hamilton,27,41,14,13,0.0,0.0,0,1,1
2009,7,Turkish Grand Prix,McLaren,Lewis Hamilton,Heikki Kovalainen,24,41,13,14,0.0,0.0,1,0,1
2009,7,Turkish Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,32,127,2,3,8.0,6.0,1,0,1
2009,7,Turkish Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,21,32,3,2,6.0,8.0,0,1,1
2009,7,Turkish Grand Prix,Renault,Fernando Alonso,Nelson Piquet Jr.,27,128,10,16,0.0,0.0,1,1,1
2009,7,Turkish Grand Prix,Renault,Nelson Piquet Jr.,Fernando Alonso,23,24,16,10,0.0,0.0,0,0,0
2009,7,Turkish Grand Prix,Toro Rosso,Sébastien Bourdais,Sébastien Buemi,30,24,18,15,0.0,0.0,0,0,0
2009,7,Turkish Grand Prix,Toro Rosso,Sébastien Buemi,Sébastien Bourdais,20,6,15,18,0.0,0.0,1,1,1
2009,7,Turkish Grand Prix,Toyota,Jarno Trulli,Timo Glock,34,205,4,8,5.0,1.0,1,1,1
2009,7,Turkish Grand Prix,Toyota,Timo Glock,Jarno Trulli,27,28,8,4,1.0,5.0,0,0,0
2009,7,Turkish Grand Prix,Williams,Kazuki Nakajima,Nico Rosberg,24,25,12,5,0.0,4.0,0,0,0
2009,7,Turkish Grand Prix,Williams,Nico Rosberg,Kazuki Nakajima,23,59,5,12,4.0,0.0,1,1,1
2009,8,British Grand Prix,BMW Sauber,Nick Heidfeld,Robert Kubica,32,157,15,13,0.0,0.0,0,0,0
2009,8,British Grand Prix,BMW Sauber,Robert Kubica,Nick Heidfeld,24,47,13,15,0.0,0.0,1,1,1
2009,8,British Grand Prix,Brawn,Jenson Button,Rubens Barrichello,29,160,6,3,3.0,6.0,0,0,0
2009,8,British Grand Prix,Brawn,Rubens Barrichello,Jenson Button,37,275,3,6,6.0,3.0,1,1,1
2009,8,British Grand Prix,Ferrari,Felipe Massa,Kimi Räikkönen,28,112,4,8,5.0,1.0,1,0,1
2009,8,British Grand Prix,Ferrari,Kimi Räikkönen,Felipe Massa,29,146,8,4,1.0,5.0,0,1,0
2009,8,British Grand Prix,Force India,Adrian Sutil,Giancarlo Fisichella,26,42,17,10,0.0,0.0,0,0,0
2009,8,British Grand Prix,Force India,Giancarlo Fisichella,Adrian Sutil,36,220,10,17,0.0,0.0,1,1,1
2009,8,British Grand Prix,McLaren,Heikki Kovalainen,Lewis Hamilton,27,42,,,,,,1,
2009,8,British Grand Prix,McLaren,Lewis Hamilton,Heikki Kovalainen,24,42,,,,,,0,
2009,8,British Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,32,128,2,1,8.0,10.0,0,0,1
2009,8,British Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,21,33,1,2,10.0,8.0,1,1,1
2009,8,British Grand Prix,Renault,Fernando Alonso,Nelson Piquet Jr.,27,129,14,12,0.0,0.0,0,1,0
2009,8,British Grand Prix,Renault,Nelson Piquet Jr.,Fernando Alonso,23,25,12,14,0.0,0.0,1,0,1
2009,8,British Grand Prix,Toro Rosso,Sébastien Bourdais,Sébastien Buemi,30,25,,,,,,1,
2009,8,British Grand Prix,Toro Rosso,Sébastien Buemi,Sébastien Bourdais,20,7,,,,,,0,
2009,8,British Grand Prix,Toyota,Jarno Trulli,Timo Glock,34,206,7,9,2.0,0.0,1,1,1
2009,8,British Grand Prix,Toyota,Timo Glock,Jarno Trulli,27,29,9,7,0.0,2.0,0,0,0
2009,8,British Grand Prix,Williams,Kazuki Nakajima,Nico Rosberg,24,26,11,5,0.0,4.0,0,1,0
2009,8,British Grand Prix,Williams,Nico Rosberg,Kazuki Nakajima,23,60,5,11,4.0,0.0,1,0,1
2009,9,German Grand Prix,BMW Sauber,Nick Heidfeld,Robert Kubica,32,158,10,14,0.0,0.0,1,1,1
2009,9,German Grand Prix,BMW Sauber,Robert Kubica,Nick Heidfeld,24,48,14,10,0.0,0.0,0,0,0
2009,9,German Grand Prix,Brawn,Jenson Button,Rubens Barrichello,29,161,5,6,4.0,3.0,1,0,1
2009,9,German Grand Prix,Brawn,Rubens Barrichello,Jenson Button,37,276,6,5,3.0,4.0,0,1,1
2009,9,German Grand Prix,Ferrari,Felipe Massa,Kimi Räikkönen,28,113,,,,,,1,
2009,9,German Grand Prix,Ferrari,Kimi Räikkönen,Felipe Massa,29,147,,,,,,0,
2009,9,German Grand Prix,Force India,Adrian Sutil,Giancarlo Fisichella,26,43,15,11,0.0,0.0,0,1,0
2009,9,German Grand Prix,Force India,Giancarlo Fisichella,Adrian Sutil,36,221,11,15,0.0,0.0,1,0,1
2009,9,German Grand Prix,McLaren,Heikki Kovalainen,Lewis Hamilton,27,43,8,18,1.0,0.0,1,0,1
2009,9,German Grand Prix,McLaren,Lewis Hamilton,Heikki Kovalainen,24,43,18,8,0.0,1.0,0,1,0
2009,9,German Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,32,129,1,2,10.0,8.0,1,1,1
2009,9,German Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,22,34,2,1,8.0,10.0,0,0,1
2009,9,German Grand Prix,Renault,Fernando Alonso,Nelson Piquet Jr.,27,130,7,13,2.0,0.0,1,0,1
2009,9,German Grand Prix,Renault,Nelson Piquet Jr.,Fernando Alonso,23,26,13,7,0.0,2.0,0,1,0
2009,9,German Grand Prix,Toro Rosso,Sébastien Bourdais,Sébastien Buemi,30,26,,,,,,0,
2009,9,German Grand Prix,Toro Rosso,Sébastien Buemi,Sébastien Bourdais,20,8,,,,,,1,
2009,9,German Grand Prix,Toyota,Jarno Trulli,Timo Glock,34,207,17,9,0.0,0.0,0,1,0
2009,9,German Grand Prix,Toyota,Timo Glock,Jarno Trulli,27,30,9,17,0.0,0.0,1,0,1
2009,9,German Grand Prix,Williams,Kazuki Nakajima,Nico Rosberg,24,27,12,4,0.0,5.0,0,1,0
2009,9,German Grand Prix,Williams,Nico Rosberg,Kazuki Nakajima,24,61,4,12,5.0,0.0,1,0,1
2009,10,Hungarian Grand Prix,BMW Sauber,Nick Heidfeld,Robert Kubica,32,159,11,13,0.0,0.0,1,1,1
2009,10,Hungarian Grand Prix,BMW Sauber,Robert Kubica,Nick Heidfeld,24,49,13,11,0.0,0.0,0,0,0
2009,10,Hungarian Grand Prix,Brawn,Jenson Button,Rubens Barrichello,29,162,7,10,2.0,0.0,1,1,1
2009,10,Hungarian Grand Prix,Brawn,Rubens Barrichello,Jenson Button,37,277,10,7,0.0,2.0,0,0,0
2009,10,Hungarian Grand Prix,Ferrari,Felipe Massa,Kimi Räikkönen,28,114,,,,,,0,
2009,10,Hungarian Grand Prix,Ferrari,Kimi Räikkönen,Felipe Massa,29,148,,,,,,1,
2009,10,Hungarian Grand Prix,Force India,Adrian Sutil,Giancarlo Fisichella,26,44,,,,,,0,
2009,10,Hungarian Grand Prix,Force India,Giancarlo Fisichella,Adrian Sutil,36,222,,,,,,1,
2009,10,Hungarian Grand Prix,McLaren,Heikki Kovalainen,Lewis Hamilton,27,44,5,1,4.0,10.0,0,0,0
2009,10,Hungarian Grand Prix,McLaren,Lewis Hamilton,Heikki Kovalainen,24,44,1,5,10.0,4.0,1,1,1
2009,10,Hungarian Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,32,130,,,,,,0,
2009,10,Hungarian Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,22,35,,,,,,1,
2009,10,Hungarian Grand Prix,Renault,Fernando Alonso,Nelson Piquet Jr.,27,131,,,,,,1,
2009,10,Hungarian Grand Prix,Renault,Nelson Piquet Jr.,Fernando Alonso,24,27,,,,,,0,
2009,10,Hungarian Grand Prix,Toro Rosso,Jaime Alguersuari,Sébastien Buemi,19,0,15,16,0.0,0.0,1,0,1
2009,10,Hungarian Grand Prix,Toro Rosso,Sébastien Buemi,Jaime Alguersuari,20,9,16,15,0.0,0.0,0,1,1
2009,10,Hungarian Grand Prix,Toyota,Jarno Trulli,Timo Glock,35,208,8,6,1.0,3.0,0,1,0
2009,10,Hungarian Grand Prix,Toyota,Timo Glock,Jarno Trulli,27,31,6,8,3.0,1.0,1,0,1
2009,10,Hungarian Grand Prix,Williams,Kazuki Nakajima,Nico Rosberg,24,28,9,4,0.0,5.0,0,0,0
2009,10,Hungarian Grand Prix,Williams,Nico Rosberg,Kazuki Nakajima,24,62,4,9,5.0,0.0,1,1,1
2009,11,European Grand Prix,BMW Sauber,Nick Heidfeld,Robert Kubica,32,160,11,8,0.0,1.0,0,0,0
2009,11,European Grand Prix,BMW Sauber,Robert Kubica,Nick Heidfeld,24,50,8,11,1.0,0.0,1,1,1
2009,11,European Grand Prix,Brawn,Jenson Button,Rubens Barrichello,29,163,7,1,2.0,10.0,0,0,0
2009,11,European Grand Prix,Brawn,Rubens Barrichello,Jenson Button,37,278,1,7,10.0,2.0,1,1,1
2009,11,European Grand Prix,Ferrari,Kimi Räikkönen,Luca Badoer,29,149,3,17,6.0,0.0,1,1,1
2009,11,European Grand Prix,Ferrari,Luca Badoer,Kimi Räikkönen,38,49,17,3,0.0,6.0,0,0,0
2009,11,European Grand Prix,Force India,Adrian Sutil,Giancarlo Fisichella,26,45,10,12,0.0,0.0,1,1,1
2009,11,European Grand Prix,Force India,Giancarlo Fisichella,Adrian Sutil,36,223,12,10,0.0,0.0,0,0,0
2009,11,European Grand Prix,McLaren,Heikki Kovalainen,Lewis Hamilton,27,45,4,2,5.0,8.0,0,0,0
2009,11,European Grand Prix,McLaren,Lewis Hamilton,Heikki Kovalainen,24,45,2,4,8.0,5.0,1,1,1
2009,11,European Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,32,131,,,,,,0,
2009,11,European Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,22,36,,,,,,1,
2009,11,European Grand Prix,Renault,Fernando Alonso,Romain Grosjean,28,132,6,15,3.0,0.0,1,1,1
2009,11,European Grand Prix,Renault,Romain Grosjean,Fernando Alonso,23,0,15,6,0.0,3.0,0,0,0
2009,11,European Grand Prix,Toro Rosso,Jaime Alguersuari,Sébastien Buemi,19,1,,,,,,0,
2009,11,European Grand Prix,Toro Rosso,Sébastien Buemi,Jaime Alguersuari,20,10,,,,,,1,
2009,11,European Grand Prix,Toyota,Jarno Trulli,Timo Glock,35,209,13,14,0.0,0.0,1,0,1
2009,11,European Grand Prix,Toyota,Timo Glock,Jarno Trulli,27,32,14,13,0.0,0.0,0,1,1
2009,11,European Grand Prix,Williams,Kazuki Nakajima,Nico Rosberg,24,29,18,5,0.0,4.0,0,0,0
2009,11,European Grand Prix,Williams,Nico Rosberg,Kazuki Nakajima,24,63,5,18,4.0,0.0,1,1,1
2009,12,Belgian Grand Prix,BMW Sauber,Nick Heidfeld,Robert Kubica,32,161,5,4,4.0,5.0,0,1,1
2009,12,Belgian Grand Prix,BMW Sauber,Robert Kubica,Nick Heidfeld,24,51,4,5,5.0,4.0,1,0,1
2009,12,Belgian Grand Prix,Brawn,Jenson Button,Rubens Barrichello,29,164,,,,,,0,
2009,12,Belgian Grand Prix,Brawn,Rubens Barrichello,Jenson Button,37,279,,,,,,1,
2009,12,Belgian Grand Prix,Ferrari,Kimi Räikkönen,Luca Badoer,29,150,1,14,10.0,0.0,1,1,1
2009,12,Belgian Grand Prix,Ferrari,Luca Badoer,Kimi Räikkönen,38,50,14,1,0.0,10.0,0,0,0
2009,12,Belgian Grand Prix,Force India,Adrian Sutil,Giancarlo Fisichella,26,46,11,2,0.0,8.0,0,0,0
2009,12,Belgian Grand Prix,Force India,Giancarlo Fisichella,Adrian Sutil,36,224,2,11,8.0,0.0,1,1,1
2009,12,Belgian Grand Prix,McLaren,Heikki Kovalainen,Lewis Hamilton,27,46,,,,,,0,
2009,12,Belgian Grand Prix,McLaren,Lewis Hamilton,Heikki Kovalainen,24,46,,,,,,1,
2009,12,Belgian Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,33,132,9,3,0.0,6.0,0,0,0
2009,12,Belgian Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,22,37,3,9,6.0,0.0,1,1,1
2009,12,Belgian Grand Prix,Renault,Fernando Alonso,Romain Grosjean,28,133,,,,,,1,
2009,12,Belgian Grand Prix,Renault,Romain Grosjean,Fernando Alonso,23,1,,,,,,0,
2009,12,Belgian Grand Prix,Toro Rosso,Jaime Alguersuari,Sébastien Buemi,19,2,,,,,,0,
2009,12,Belgian Grand Prix,Toro Rosso,Sébastien Buemi,Jaime Alguersuari,20,11,,,,,,1,
2009,12,Belgian Grand Prix,Toyota,Jarno Trulli,Timo Glock,35,210,,,,,,1,
2009,12,Belgian Grand Prix,Toyota,Timo Glock,Jarno Trulli,27,33,,,,,,0,
2009,12,Belgian Grand Prix,Williams,Kazuki Nakajima,Nico Rosberg,24,30,13,8,0.0,1.0,0,0,0
2009,12,Belgian Grand Prix,Williams,Nico Rosberg,Kazuki Nakajima,24,64,8,13,1.0,0.0,1,1,1
2009,13,Italian Grand Prix,BMW Sauber,Nick Heidfeld,Robert Kubica,32,162,,,,,,0,
2009,13,Italian Grand Prix,BMW Sauber,Robert Kubica,Nick Heidfeld,24,52,,,,,,1,
2009,13,Italian Grand Prix,Brawn,Jenson Button,Rubens Barrichello,29,165,2,1,8.0,10.0,0,0,1
2009,13,Italian Grand Prix,Brawn,Rubens Barrichello,Jenson Button,37,280,1,2,10.0,8.0,1,1,1
2009,13,Italian Grand Prix,Ferrari,Giancarlo Fisichella,Kimi Räikkönen,36,225,9,3,0.0,6.0,0,0,0
2009,13,Italian Grand Prix,Ferrari,Kimi Räikkönen,Giancarlo Fisichella,29,151,3,9,6.0,0.0,1,1,1
2009,13,Italian Grand Prix,Force India,Adrian Sutil,Vitantonio Liuzzi,26,47,,,,,,1,
2009,13,Italian Grand Prix,Force India,Vitantonio Liuzzi,Adrian Sutil,29,39,,,,,,0,
2009,13,Italian Grand Prix,McLaren,Heikki Kovalainen,Lewis Hamilton,27,47,,,,,,0,
2009,13,Italian Grand Prix,McLaren,Lewis Hamilton,Heikki Kovalainen,24,47,,,,,,1,
2009,13,Italian Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,33,133,,,,,,0,
2009,13,Italian Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,22,38,,,,,,1,
2009,13,Italian Grand Prix,Renault,Fernando Alonso,Romain Grosjean,28,134,5,15,4.0,0.0,1,1,1
2009,13,Italian Grand Prix,Renault,Romain Grosjean,Fernando Alonso,23,2,15,5,0.0,4.0,0,0,0
2009,13,Italian Grand Prix,Toro Rosso,Jaime Alguersuari,Sébastien Buemi,19,3,,,,,,0,
2009,13,Italian Grand Prix,Toro Rosso,Sébastien Buemi,Jaime Alguersuari,20,12,,,,,,1,
2009,13,Italian Grand Prix,Toyota,Jarno Trulli,Timo Glock,35,211,14,11,0.0,0.0,0,1,0
2009,13,Italian Grand Prix,Toyota,Timo Glock,Jarno Trulli,27,34,11,14,0.0,0.0,1,0,1
2009,13,Italian Grand Prix,Williams,Kazuki Nakajima,Nico Rosberg,24,31,10,16,0.0,0.0,1,1,1
2009,13,Italian Grand Prix,Williams,Nico Rosberg,Kazuki Nakajima,24,65,16,10,0.0,0.0,0,0,0
2009,14,Singapore Grand Prix,BMW Sauber,Nick Heidfeld,Robert Kubica,32,163,,,,,,1,
2009,14,Singapore Grand Prix,BMW Sauber,Robert Kubica,Nick Heidfeld,24,53,,,,,,0,
2009,14,Singapore Grand Prix,Brawn,Jenson Button,Rubens Barrichello,29,166,5,6,4.0,3.0,1,0,1
2009,14,Singapore Grand Prix,Brawn,Rubens Barrichello,Jenson Button,37,281,6,5,3.0,4.0,0,1,1
2009,14,Singapore Grand Prix,Ferrari,Giancarlo Fisichella,Kimi Räikkönen,36,226,13,10,0.0,0.0,0,0,0
2009,14,Singapore Grand Prix,Ferrari,Kimi Räikkönen,Giancarlo Fisichella,29,152,10,13,0.0,0.0,1,1,1
2009,14,Singapore Grand Prix,Force India,Adrian Sutil,Vitantonio Liuzzi,26,48,,,,,,1,
2009,14,Singapore Grand Prix,Force India,Vitantonio Liuzzi,Adrian Sutil,29,40,,,,,,0,
2009,14,Singapore Grand Prix,McLaren,Heikki Kovalainen,Lewis Hamilton,27,48,7,1,2.0,10.0,0,0,0
2009,14,Singapore Grand Prix,McLaren,Lewis Hamilton,Heikki Kovalainen,24,48,1,7,10.0,2.0,1,1,1
2009,14,Singapore Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,33,134,,,,,,0,
2009,14,Singapore Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,22,39,,,,,,1,
2009,14,Singapore Grand Prix,Renault,Fernando Alonso,Romain Grosjean,28,135,,,,,,1,
2009,14,Singapore Grand Prix,Renault,Romain Grosjean,Fernando Alonso,23,3,,,,,,0,
2009,14,Singapore Grand Prix,Toro Rosso,Jaime Alguersuari,Sébastien Buemi,19,4,,,,,,0,
2009,14,Singapore Grand Prix,Toro Rosso,Sébastien Buemi,Jaime Alguersuari,20,13,,,,,,1,
2009,14,Singapore Grand Prix,Toyota,Jarno Trulli,Timo Glock,35,212,12,2,0.0,8.0,0,0,0
2009,14,Singapore Grand Prix,Toyota,Timo Glock,Jarno Trulli,27,35,2,12,8.0,0.0,1,1,1
2009,14,Singapore Grand Prix,Williams,Kazuki Nakajima,Nico Rosberg,24,32,9,11,0.0,0.0,1,0,1
2009,14,Singapore Grand Prix,Williams,Nico Rosberg,Kazuki Nakajima,24,66,11,9,0.0,0.0,0,1,0
2009,15,Japanese Grand Prix,BMW Sauber,Nick Heidfeld,Robert Kubica,32,164,6,9,3.0,0.0,1,1,1
2009,15,Japanese Grand Prix,BMW Sauber,Robert Kubica,Nick Heidfeld,24,54,9,6,0.0,3.0,0,0,0
2009,15,Japanese Grand Prix,Brawn,Jenson Button,Rubens Barrichello,29,167,8,7,1.0,2.0,0,0,1
2009,15,Japanese Grand Prix,Brawn,Rubens Barrichello,Jenson Button,37,282,7,8,2.0,1.0,1,1,1
2009,15,Japanese Grand Prix,Ferrari,Giancarlo Fisichella,Kimi Räikkönen,36,227,12,4,0.0,5.0,0,0,0
2009,15,Japanese Grand Prix,Ferrari,Kimi Räikkönen,Giancarlo Fisichella,29,153,4,12,5.0,0.0,1,1,1
2009,15,Japanese Grand Prix,Force India,Adrian Sutil,Vitantonio Liuzzi,26,49,13,14,0.0,0.0,1,1,1
2009,15,Japanese Grand Prix,Force India,Vitantonio Liuzzi,Adrian Sutil,29,41,14,13,0.0,0.0,0,0,1
2009,15,Japanese Grand Prix,McLaren,Heikki Kovalainen,Lewis Hamilton,27,49,11,3,0.0,6.0,0,0,0
2009,15,Japanese Grand Prix,McLaren,Lewis Hamilton,Heikki Kovalainen,24,49,3,11,6.0,0.0,1,1,1
2009,15,Japanese Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,33,135,17,1,0.0,10.0,0,,0
2009,15,Japanese Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,22,40,1,17,10.0,0.0,1,,1
2009,15,Japanese Grand Prix,Renault,Fernando Alonso,Romain Grosjean,28,136,10,16,0.0,0.0,1,1,1
2009,15,Japanese Grand Prix,Renault,Romain Grosjean,Fernando Alonso,23,4,16,10,0.0,0.0,0,0,0
2009,15,Japanese Grand Prix,Toro Rosso,Jaime Alguersuari,Sébastien Buemi,19,5,,,,,,0,
2009,15,Japanese Grand Prix,Toro Rosso,Sébastien Buemi,Jaime Alguersuari,20,14,,,,,,1,
2009,15,Japanese Grand Prix,Toyota,Jarno Trulli,Timo Glock,35,213,,,,,,1,
2009,15,Japanese Grand Prix,Toyota,Timo Glock,Jarno Trulli,27,36,,,,,,0,
2009,15,Japanese Grand Prix,Williams,Kazuki Nakajima,Nico Rosberg,24,33,15,5,0.0,4.0,0,0,0
2009,15,Japanese Grand Prix,Williams,Nico Rosberg,Kazuki Nakajima,24,67,5,15,4.0,0.0,1,1,1
2009,16,Brazilian Grand Prix,BMW Sauber,Nick Heidfeld,Robert Kubica,32,165,,,,,,0,
2009,16,Brazilian Grand Prix,BMW Sauber,Robert Kubica,Nick Heidfeld,24,55,,,,,,1,
2009,16,Brazilian Grand Prix,Brawn,Jenson Button,Rubens Barrichello,29,168,5,8,4.0,1.0,1,0,1
2009,16,Brazilian Grand Prix,Brawn,Rubens Barrichello,Jenson Button,37,283,8,5,1.0,4.0,0,1,0
2009,16,Brazilian Grand Prix,Ferrari,Giancarlo Fisichella,Kimi Räikkönen,36,228,11,6,0.0,3.0,0,0,0
2009,16,Brazilian Grand Prix,Ferrari,Kimi Räikkönen,Giancarlo Fisichella,30,154,6,11,3.0,0.0,1,1,1
2009,16,Brazilian Grand Prix,Force India,Adrian Sutil,Vitantonio Liuzzi,26,50,,,,,,1,
2009,16,Brazilian Grand Prix,Force India,Vitantonio Liuzzi,Adrian Sutil,29,42,,,,,,0,
2009,16,Brazilian Grand Prix,McLaren,Heikki Kovalainen,Lewis Hamilton,27,50,9,3,0.0,6.0,0,1,0
2009,16,Brazilian Grand Prix,McLaren,Lewis Hamilton,Heikki Kovalainen,24,50,3,9,6.0,0.0,1,0,1
2009,16,Brazilian Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,33,136,1,4,10.0,5.0,1,1,1
2009,16,Brazilian Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,22,41,4,1,5.0,10.0,0,0,0
2009,16,Brazilian Grand Prix,Renault,Fernando Alonso,Romain Grosjean,28,137,,,,,,1,
2009,16,Brazilian Grand Prix,Renault,Romain Grosjean,Fernando Alonso,23,5,,,,,,0,
2009,16,Brazilian Grand Prix,Toro Rosso,Jaime Alguersuari,Sébastien Buemi,19,6,14,7,0.0,2.0,0,0,0
2009,16,Brazilian Grand Prix,Toro Rosso,Sébastien Buemi,Jaime Alguersuari,20,15,7,14,2.0,0.0,1,1,1
2009,16,Brazilian Grand Prix,Toyota,Jarno Trulli,Kamui Kobayashi,35,214,,,,,,1,
2009,16,Brazilian Grand Prix,Toyota,Kamui Kobayashi,Jarno Trulli,23,0,,,,,,0,
2009,16,Brazilian Grand Prix,Williams,Kazuki Nakajima,Nico Rosberg,24,34,,,,,,0,
2009,16,Brazilian Grand Prix,Williams,Nico Rosberg,Kazuki Nakajima,24,68,,,,,,1,
2009,17,Abu Dhabi Grand Prix,BMW Sauber,Nick Heidfeld,Robert Kubica,32,166,5,10,4.0,0.0,1,0,1
2009,17,Abu Dhabi Grand Prix,BMW Sauber,Robert Kubica,Nick Heidfeld,24,56,10,5,0.0,4.0,0,1,0
2009,17,Abu Dhabi Grand Prix,Brawn,Jenson Button,Rubens Barrichello,29,169,3,4,6.0,5.0,1,0,1
2009,17,Abu Dhabi Grand Prix,Brawn,Rubens Barrichello,Jenson Button,37,284,4,3,5.0,6.0,0,1,1
2009,17,Abu Dhabi Grand Prix,Ferrari,Giancarlo Fisichella,Kimi Räikkönen,36,229,16,12,0.0,0.0,0,0,0
2009,17,Abu Dhabi Grand Prix,Ferrari,Kimi Räikkönen,Giancarlo Fisichella,30,155,12,16,0.0,0.0,1,1,1
2009,17,Abu Dhabi Grand Prix,Force India,Adrian Sutil,Vitantonio Liuzzi,26,51,17,15,0.0,0.0,0,0,0
2009,17,Abu Dhabi Grand Prix,Force India,Vitantonio Liuzzi,Adrian Sutil,29,43,15,17,0.0,0.0,1,1,1
2009,17,Abu Dhabi Grand Prix,McLaren,Heikki Kovalainen,Lewis Hamilton,28,51,,,,,,0,
2009,17,Abu Dhabi Grand Prix,McLaren,Lewis Hamilton,Heikki Kovalainen,24,51,,,,,,1,
2009,17,Abu Dhabi Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,33,137,2,1,8.0,10.0,0,0,1
2009,17,Abu Dhabi Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,22,42,1,2,10.0,8.0,1,1,1
2009,17,Abu Dhabi Grand Prix,Renault,Fernando Alonso,Romain Grosjean,28,138,14,18,0.0,0.0,1,1,1
2009,17,Abu Dhabi Grand Prix,Renault,Romain Grosjean,Fernando Alonso,23,6,18,14,0.0,0.0,0,0,0
2009,17,Abu Dhabi Grand Prix,Toro Rosso,Jaime Alguersuari,Sébastien Buemi,19,7,,,,,,0,
2009,17,Abu Dhabi Grand Prix,Toro Rosso,Sébastien Buemi,Jaime Alguersuari,21,16,,,,,,1,
2009,17,Abu Dhabi Grand Prix,Toyota,Jarno Trulli,Kamui Kobayashi,35,215,7,6,2.0,3.0,0,1,1
2009,17,Abu Dhabi Grand Prix,Toyota,Kamui Kobayashi,Jarno Trulli,23,1,6,7,3.0,2.0,1,0,1
2009,17,Abu Dhabi Grand Prix,Williams,Kazuki Nakajima,Nico Rosberg,24,35,13,9,0.0,0.0,0,0,0
2009,17,Abu Dhabi Grand Prix,Williams,Nico Rosberg,Kazuki Nakajima,24,69,9,13,0.0,0.0,1,1,1
2010,1,Bahrain Grand Prix,Ferrari,Felipe Massa,Fernando Alonso,28,114,2,1,18.0,25.0,0,1,1
2010,1,Bahrain Grand Prix,Ferrari,Fernando Alonso,Felipe Massa,28,139,1,2,25.0,18.0,1,0,1
2010,1,Bahrain Grand Prix,Force India,Adrian Sutil,Vitantonio Liuzzi,27,52,12,9,0.0,2.0,0,1,0
2010,1,Bahrain Grand Prix,Force India,Vitantonio Liuzzi,Adrian Sutil,29,44,9,12,2.0,0.0,1,0,1
2010,1,Bahrain Grand Prix,HRT,Bruno Senna,Karun Chandhok,26,0,,,,,,1,
2010,1,Bahrain Grand Prix,HRT,Karun Chandhok,Bruno Senna,26,0,,,,,,0,
2010,1,Bahrain Grand Prix,Lotus,Heikki Kovalainen,Jarno Trulli,28,52,,,,,,0,
2010,1,Bahrain Grand Prix,Lotus,Jarno Trulli,Heikki Kovalainen,35,216,,,,,,1,
2010,1,Bahrain Grand Prix,McLaren,Jenson Button,Lewis Hamilton,30,170,7,3,6.0,15.0,0,0,0
2010,1,Bahrain Grand Prix,McLaren,Lewis Hamilton,Jenson Button,25,52,3,7,15.0,6.0,1,1,1
2010,1,Bahrain Grand Prix,Mercedes,Michael Schumacher,Nico Rosberg,41,249,6,5,8.0,10.0,0,0,1
2010,1,Bahrain Grand Prix,Mercedes,Nico Rosberg,Michael Schumacher,24,70,5,6,10.0,8.0,1,1,1
2010,1,Bahrain Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,33,138,8,4,4.0,12.0,0,0,0
2010,1,Bahrain Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,22,43,4,8,12.0,4.0,1,1,1
2010,1,Bahrain Grand Prix,Renault,Robert Kubica,Vitaly Petrov,25,57,,,,,,1,
2010,1,Bahrain Grand Prix,Renault,Vitaly Petrov,Robert Kubica,25,0,,,,,,0,
2010,1,Bahrain Grand Prix,Sauber,Kamui Kobayashi,Pedro de la Rosa,23,2,,,,,,0,
2010,1,Bahrain Grand Prix,Sauber,Pedro de la Rosa,Kamui Kobayashi,39,70,,,,,,1,
2010,1,Bahrain Grand Prix,Toro Rosso,Jaime Alguersuari,Sébastien Buemi,19,8,,,,,,0,
2010,1,Bahrain Grand Prix,Toro Rosso,Sébastien Buemi,Jaime Alguersuari,21,17,,,,,,1,
2010,1,Bahrain Grand Prix,Virgin,Lucas di Grassi,Timo Glock,25,0,,,,,,0,
2010,1,Bahrain Grand Prix,Virgin,Timo Glock,Lucas di Grassi,27,36,,,,,,1,
2010,1,Bahrain Grand Prix,Williams,Nico Hülkenberg,Rubens Barrichello,22,0,14,10,0.0,1.0,0,0,0
2010,1,Bahrain Grand Prix,Williams,Rubens Barrichello,Nico Hülkenberg,37,285,10,14,1.0,0.0,1,1,1
2010,2,Australian Grand Prix,Ferrari,Felipe Massa,Fernando Alonso,28,115,3,4,15.0,12.0,1,0,1
2010,2,Australian Grand Prix,Ferrari,Fernando Alonso,Felipe Massa,28,140,4,3,12.0,15.0,0,1,1
2010,2,Australian Grand Prix,Force India,Adrian Sutil,Vitantonio Liuzzi,27,53,,,,,,1,
2010,2,Australian Grand Prix,Force India,Vitantonio Liuzzi,Adrian Sutil,29,45,,,,,,0,
2010,2,Australian Grand Prix,HRT,Bruno Senna,Karun Chandhok,26,1,,,,,,1,
2010,2,Australian Grand Prix,HRT,Karun Chandhok,Bruno Senna,26,1,,,,,,0,
2010,2,Australian Grand Prix,Lotus,Heikki Kovalainen,Jarno Trulli,28,53,,,,,,1,
2010,2,Australian Grand Prix,Lotus,Jarno Trulli,Heikki Kovalainen,35,217,,,,,,0,
2010,2,Australian Grand Prix,McLaren,Jenson Button,Lewis Hamilton,30,171,1,6,25.0,8.0,1,1,1
2010,2,Australian Grand Prix,McLaren,Lewis Hamilton,Jenson Button,25,53,6,1,8.0,25.0,0,0,0
2010,2,Australian Grand Prix,Mercedes,Michael Schumacher,Nico Rosberg,41,250,10,5,1.0,10.0,0,0,0
2010,2,Australian Grand Prix,Mercedes,Nico Rosberg,Michael Schumacher,24,71,5,10,10.0,1.0,1,1,1
2010,2,Australian Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,33,139,,,,,,0,
2010,2,Australian Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,22,44,,,,,,1,
2010,2,Australian Grand Prix,Renault,Robert Kubica,Vitaly Petrov,25,58,,,,,,1,
2010,2,Australian Grand Prix,Renault,Vitaly Petrov,Robert Kubica,25,1,,,,,,0,
2010,2,Australian Grand Prix,Sauber,Kamui Kobayashi,Pedro de la Rosa,23,3,,,,,,0,
2010,2,Australian Grand Prix,Sauber,Pedro de la Rosa,Kamui Kobayashi,39,71,,,,,,1,
2010,2,Australian Grand Prix,Toro Rosso,Jaime Alguersuari,Sébastien Buemi,20,9,,,,,,0,
2010,2,Australian Grand Prix,Toro Rosso,Sébastien Buemi,Jaime Alguersuari,21,18,,,,,,1,
2010,2,Australian Grand Prix,Virgin,Lucas di Grassi,Timo Glock,25,1,,,,,,0,
2010,2,Australian Grand Prix,Virgin,Timo Glock,Lucas di Grassi,28,37,,,,,,1,
2010,2,Australian Grand Prix,Williams,Nico Hülkenberg,Rubens Barrichello,22,1,,,,,,0,
2010,2,Australian Grand Prix,Williams,Rubens Barrichello,Nico Hülkenberg,37,286,,,,,,1,
2010,3,Malaysian Grand Prix,Ferrari,Felipe Massa,Fernando Alonso,28,116,,,,,,0,
2010,3,Malaysian Grand Prix,Ferrari,Fernando Alonso,Felipe Massa,28,141,,,,,,1,
2010,3,Malaysian Grand Prix,Force India,Adrian Sutil,Vitantonio Liuzzi,27,54,,,,,,1,
2010,3,Malaysian Grand Prix,Force India,Vitantonio Liuzzi,Adrian Sutil,29,46,,,,,,0,
2010,3,Malaysian Grand Prix,HRT,Bruno Senna,Karun Chandhok,26,2,16,15,0.0,0.0,0,0,1
2010,3,Malaysian Grand Prix,HRT,Karun Chandhok,Bruno Senna,26,2,15,16,0.0,0.0,1,1,1
2010,3,Malaysian Grand Prix,Lotus,Heikki Kovalainen,Jarno Trulli,28,54,18,17,0.0,0.0,0,1,1
2010,3,Malaysian Grand Prix,Lotus,Jarno Trulli,Heikki Kovalainen,35,217,17,18,0.0,0.0,1,0,1
2010,3,Malaysian Grand Prix,McLaren,Jenson Button,Lewis Hamilton,30,172,8,6,4.0,8.0,0,1,0
2010,3,Malaysian Grand Prix,McLaren,Lewis Hamilton,Jenson Button,25,54,6,8,8.0,4.0,1,0,1
2010,3,Malaysian Grand Prix,Mercedes,Michael Schumacher,Nico Rosberg,41,251,,,,,,0,
2010,3,Malaysian Grand Prix,Mercedes,Nico Rosberg,Michael Schumacher,24,72,,,,,,1,
2010,3,Malaysian Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,33,140,2,1,18.0,25.0,0,1,1
2010,3,Malaysian Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,22,45,1,2,25.0,18.0,1,0,1
2010,3,Malaysian Grand Prix,Renault,Robert Kubica,Vitaly Petrov,25,59,,,,,,1,
2010,3,Malaysian Grand Prix,Renault,Vitaly Petrov,Robert Kubica,25,2,,,,,,0,
2010,3,Malaysian Grand Prix,Sauber,Kamui Kobayashi,Pedro de la Rosa,23,4,,,,,,1,
2010,3,Malaysian Grand Prix,Sauber,Pedro de la Rosa,Kamui Kobayashi,39,72,,,,,,0,
2010,3,Malaysian Grand Prix,Toro Rosso,Jaime Alguersuari,Sébastien Buemi,20,10,9,11,2.0,0.0,1,0,1
2010,3,Malaysian Grand Prix,Toro Rosso,Sébastien Buemi,Jaime Alguersuari,21,19,11,9,0.0,2.0,0,1,0
2010,3,Malaysian Grand Prix,Virgin,Lucas di Grassi,Timo Glock,25,2,,,,,,0,
2010,3,Malaysian Grand Prix,Virgin,Timo Glock,Lucas di Grassi,28,38,,,,,,1,
2010,3,Malaysian Grand Prix,Williams,Nico Hülkenberg,Rubens Barrichello,22,2,10,12,1.0,0.0,1,1,1
2010,3,Malaysian Grand Prix,Williams,Rubens Barrichello,Nico Hülkenberg,37,287,12,10,0.0,1.0,0,0,0
2010,4,Chinese Grand Prix,Ferrari,Felipe Massa,Fernando Alonso,28,117,9,4,2.0,12.0,0,0,0
2010,4,Chinese Grand Prix,Ferrari,Fernando Alonso,Felipe Massa,28,142,4,9,12.0,2.0,1,1,1
2010,4,Chinese Grand Prix,Force India,Adrian Sutil,Vitantonio Liuzzi,27,55,,,,,,1,
2010,4,Chinese Grand Prix,Force India,Vitantonio Liuzzi,Adrian Sutil,29,47,,,,,,0,
2010,4,Chinese Grand Prix,HRT,Bruno Senna,Karun Chandhok,26,3,16,17,0.0,0.0,1,1,1
2010,4,Chinese Grand Prix,HRT,Karun Chandhok,Bruno Senna,26,3,17,16,0.0,0.0,0,0,1
2010,4,Chinese Grand Prix,Lotus,Heikki Kovalainen,Jarno Trulli,28,55,,,,,,0,
2010,4,Chinese Grand Prix,Lotus,Jarno Trulli,Heikki Kovalainen,35,218,,,,,,1,
2010,4,Chinese Grand Prix,McLaren,Jenson Button,Lewis Hamilton,30,173,1,2,25.0,18.0,1,1,1
2010,4,Chinese Grand Prix,McLaren,Lewis Hamilton,Jenson Button,25,55,2,1,18.0,25.0,0,0,1
2010,4,Chinese Grand Prix,Mercedes,Michael Schumacher,Nico Rosberg,41,252,10,3,1.0,15.0,0,0,0
2010,4,Chinese Grand Prix,Mercedes,Nico Rosberg,Michael Schumacher,24,73,3,10,15.0,1.0,1,1,1
2010,4,Chinese Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,33,141,8,6,4.0,8.0,0,0,0
2010,4,Chinese Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,22,46,6,8,8.0,4.0,1,1,1
2010,4,Chinese Grand Prix,Renault,Robert Kubica,Vitaly Petrov,25,60,5,7,10.0,6.0,1,1,1
2010,4,Chinese Grand Prix,Renault,Vitaly Petrov,Robert Kubica,25,3,7,5,6.0,10.0,0,0,0
2010,4,Chinese Grand Prix,Sauber,Kamui Kobayashi,Pedro de la Rosa,23,5,,,,,,1,
2010,4,Chinese Grand Prix,Sauber,Pedro de la Rosa,Kamui Kobayashi,39,72,,,,,,0,
2010,4,Chinese Grand Prix,Toro Rosso,Jaime Alguersuari,Sébastien Buemi,20,11,,,,,,1,
2010,4,Chinese Grand Prix,Toro Rosso,Sébastien Buemi,Jaime Alguersuari,21,20,,,,,,0,
2010,4,Chinese Grand Prix,Virgin,Lucas di Grassi,Timo Glock,25,3,,,,,,0,
2010,4,Chinese Grand Prix,Virgin,Timo Glock,Lucas di Grassi,28,39,,,,,,1,
2010,4,Chinese Grand Prix,Williams,Nico Hülkenberg,Rubens Barrichello,22,3,15,12,0.0,0.0,0,0,0
2010,4,Chinese Grand Prix,Williams,Rubens Barrichello,Nico Hülkenberg,37,288,12,15,0.0,0.0,1,1,1
2010,5,Spanish Grand Prix,Ferrari,Felipe Massa,Fernando Alonso,29,118,6,2,8.0,18.0,0,0,0
2010,5,Spanish Grand Prix,Ferrari,Fernando Alonso,Felipe Massa,28,143,2,6,18.0,8.0,1,1,1
2010,5,Spanish Grand Prix,Force India,Adrian Sutil,Vitantonio Liuzzi,27,56,,,,,,1,
2010,5,Spanish Grand Prix,Force India,Vitantonio Liuzzi,Adrian Sutil,29,48,,,,,,0,
2010,5,Spanish Grand Prix,HRT,Bruno Senna,Karun Chandhok,26,4,,,,,,0,
2010,5,Spanish Grand Prix,HRT,Karun Chandhok,Bruno Senna,26,4,,,,,,1,
2010,5,Spanish Grand Prix,Lotus,Heikki Kovalainen,Jarno Trulli,28,56,,,,,,0,
2010,5,Spanish Grand Prix,Lotus,Jarno Trulli,Heikki Kovalainen,35,219,,,,,,1,
2010,5,Spanish Grand Prix,McLaren,Jenson Button,Lewis Hamilton,30,174,,,,,,0,
2010,5,Spanish Grand Prix,McLaren,Lewis Hamilton,Jenson Button,25,56,,,,,,1,
2010,5,Spanish Grand Prix,Mercedes,Michael Schumacher,Nico Rosberg,41,253,4,13,12.0,0.0,1,1,1
2010,5,Spanish Grand Prix,Mercedes,Nico Rosberg,Michael Schumacher,24,74,13,4,0.0,12.0,0,0,0
2010,5,Spanish Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,33,142,1,3,25.0,15.0,1,1,1
2010,5,Spanish Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,22,47,3,1,15.0,25.0,0,0,0
2010,5,Spanish Grand Prix,Renault,Robert Kubica,Vitaly Petrov,25,61,8,11,4.0,0.0,1,1,1
2010,5,Spanish Grand Prix,Renault,Vitaly Petrov,Robert Kubica,25,4,11,8,0.0,4.0,0,0,0
2010,5,Spanish Grand Prix,Sauber,Kamui Kobayashi,Pedro de la Rosa,23,6,,,,,,1,
2010,5,Spanish Grand Prix,Sauber,Pedro de la Rosa,Kamui Kobayashi,39,73,,,,,,0,
2010,5,Spanish Grand Prix,Toro Rosso,Jaime Alguersuari,Sébastien Buemi,20,12,,,,,,0,
2010,5,Spanish Grand Prix,Toro Rosso,Sébastien Buemi,Jaime Alguersuari,21,21,,,,,,1,
2010,5,Spanish Grand Prix,Virgin,Lucas di Grassi,Timo Glock,25,4,19,18,0.0,0.0,0,0,1
2010,5,Spanish Grand Prix,Virgin,Timo Glock,Lucas di Grassi,28,39,18,19,0.0,0.0,1,1,1
2010,5,Spanish Grand Prix,Williams,Nico Hülkenberg,Rubens Barrichello,22,4,16,9,0.0,2.0,0,1,0
2010,5,Spanish Grand Prix,Williams,Rubens Barrichello,Nico Hülkenberg,37,289,9,16,2.0,0.0,1,0,1
2010,6,Monaco Grand Prix,Ferrari,Felipe Massa,Fernando Alonso,29,119,4,6,12.0,8.0,1,,1
2010,6,Monaco Grand Prix,Ferrari,Fernando Alonso,Felipe Massa,28,144,6,4,8.0,12.0,0,,0
2010,6,Monaco Grand Prix,Force India,Adrian Sutil,Vitantonio Liuzzi,27,57,8,9,4.0,2.0,1,0,1
2010,6,Monaco Grand Prix,Force India,Vitantonio Liuzzi,Adrian Sutil,29,49,9,8,2.0,4.0,0,1,1
2010,6,Monaco Grand Prix,HRT,Bruno Senna,Karun Chandhok,26,5,,,,,,1,
2010,6,Monaco Grand Prix,HRT,Karun Chandhok,Bruno Senna,26,5,,,,,,0,
2010,6,Monaco Grand Prix,Lotus,Heikki Kovalainen,Jarno Trulli,28,56,,,,,,1,
2010,6,Monaco Grand Prix,Lotus,Jarno Trulli,Heikki Kovalainen,35,220,,,,,,0,
2010,6,Monaco Grand Prix,McLaren,Jenson Button,Lewis Hamilton,30,175,,,,,,0,
2010,6,Monaco Grand Prix,McLaren,Lewis Hamilton,Jenson Button,25,57,,,,,,1,
2010,6,Monaco Grand Prix,Mercedes,Michael Schumacher,Nico Rosberg,41,254,12,7,0.0,6.0,0,0,0
2010,6,Monaco Grand Prix,Mercedes,Nico Rosberg,Michael Schumacher,24,75,7,12,6.0,0.0,1,1,1
2010,6,Monaco Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,33,143,1,2,25.0,18.0,1,1,1
2010,6,Monaco Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,22,48,2,1,18.0,25.0,0,0,1
2010,6,Monaco Grand Prix,Renault,Robert Kubica,Vitaly Petrov,25,62,,,,,,1,
2010,6,Monaco Grand Prix,Renault,Vitaly Petrov,Robert Kubica,25,5,,,,,,0,
2010,6,Monaco Grand Prix,Sauber,Kamui Kobayashi,Pedro de la Rosa,23,7,,,,,,0,
2010,6,Monaco Grand Prix,Sauber,Pedro de la Rosa,Kamui Kobayashi,39,74,,,,,,1,
2010,6,Monaco Grand Prix,Toro Rosso,Jaime Alguersuari,Sébastien Buemi,20,13,11,10,0.0,1.0,0,0,1
2010,6,Monaco Grand Prix,Toro Rosso,Sébastien Buemi,Jaime Alguersuari,21,22,10,11,1.0,0.0,1,1,1
2010,6,Monaco Grand Prix,Virgin,Lucas di Grassi,Timo Glock,25,5,,,,,,0,
2010,6,Monaco Grand Prix,Virgin,Timo Glock,Lucas di Grassi,28,40,,,,,,1,
2010,6,Monaco Grand Prix,Williams,Nico Hülkenberg,Rubens Barrichello,22,5,,,,,,0,
2010,6,Monaco Grand Prix,Williams,Rubens Barrichello,Nico Hülkenberg,37,290,,,,,,1,
2010,7,Turkish Grand Prix,Ferrari,Felipe Massa,Fernando Alonso,29,120,7,8,6.0,4.0,1,1,1
2010,7,Turkish Grand Prix,Ferrari,Fernando Alonso,Felipe Massa,28,145,8,7,4.0,6.0,0,0,1
2010,7,Turkish Grand Prix,Force India,Adrian Sutil,Vitantonio Liuzzi,27,58,9,13,2.0,0.0,1,1,1
2010,7,Turkish Grand Prix,Force India,Vitantonio Liuzzi,Adrian Sutil,29,50,13,9,0.0,2.0,0,0,0
2010,7,Turkish Grand Prix,HRT,Bruno Senna,Karun Chandhok,26,6,,,,,,1,
2010,7,Turkish Grand Prix,HRT,Karun Chandhok,Bruno Senna,26,6,,,,,,0,
2010,7,Turkish Grand Prix,Lotus,Heikki Kovalainen,Jarno Trulli,28,57,,,,,,0,
2010,7,Turkish Grand Prix,Lotus,Jarno Trulli,Heikki Kovalainen,35,221,,,,,,1,
2010,7,Turkish Grand Prix,McLaren,Jenson Button,Lewis Hamilton,30,176,2,1,18.0,25.0,0,0,1
2010,7,Turkish Grand Prix,McLaren,Lewis Hamilton,Jenson Button,25,58,1,2,25.0,18.0,1,1,1
2010,7,Turkish Grand Prix,Mercedes,Michael Schumacher,Nico Rosberg,41,255,4,5,12.0,10.0,1,1,1
2010,7,Turkish Grand Prix,Mercedes,Nico Rosberg,Michael Schumacher,24,76,5,4,10.0,12.0,0,0,1
2010,7,Turkish Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,33,144,,,,,,1,
2010,7,Turkish Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,22,49,,,,,,0,
2010,7,Turkish Grand Prix,Renault,Robert Kubica,Vitaly Petrov,25,63,6,15,8.0,0.0,1,1,1
2010,7,Turkish Grand Prix,Renault,Vitaly Petrov,Robert Kubica,25,6,15,6,0.0,8.0,0,0,0
2010,7,Turkish Grand Prix,Sauber,Kamui Kobayashi,Pedro de la Rosa,23,8,10,11,1.0,0.0,1,1,1
2010,7,Turkish Grand Prix,Sauber,Pedro de la Rosa,Kamui Kobayashi,39,75,11,10,0.0,1.0,0,0,1
2010,7,Turkish Grand Prix,Toro Rosso,Jaime Alguersuari,Sébastien Buemi,20,14,12,16,0.0,0.0,1,0,1
2010,7,Turkish Grand Prix,Toro Rosso,Sébastien Buemi,Jaime Alguersuari,21,23,16,12,0.0,0.0,0,1,0
2010,7,Turkish Grand Prix,Virgin,Lucas di Grassi,Timo Glock,25,6,19,18,0.0,0.0,0,0,1
2010,7,Turkish Grand Prix,Virgin,Timo Glock,Lucas di Grassi,28,41,18,19,0.0,0.0,1,1,1
2010,7,Turkish Grand Prix,Williams,Nico Hülkenberg,Rubens Barrichello,22,6,17,14,0.0,0.0,0,0,0
2010,7,Turkish Grand Prix,Williams,Rubens Barrichello,Nico Hülkenberg,38,291,14,17,0.0,0.0,1,1,1
2010,8,Canadian Grand Prix,Ferrari,Felipe Massa,Fernando Alonso,29,121,15,3,0.0,15.0,0,0,0
2010,8,Canadian Grand Prix,Ferrari,Fernando Alonso,Felipe Massa,28,146,3,15,15.0,0.0,1,1,1
2010,8,Canadian Grand Prix,Force India,Adrian Sutil,Vitantonio Liuzzi,27,59,10,9,1.0,2.0,0,0,1
2010,8,Canadian Grand Prix,Force India,Vitantonio Liuzzi,Adrian Sutil,29,51,9,10,2.0,1.0,1,1,1
2010,8,Canadian Grand Prix,HRT,Bruno Senna,Karun Chandhok,26,7,,,,,,1,
2010,8,Canadian Grand Prix,HRT,Karun Chandhok,Bruno Senna,26,7,,,,,,0,
2010,8,Canadian Grand Prix,Lotus,Heikki Kovalainen,Jarno Trulli,28,58,,,,,,1,
2010,8,Canadian Grand Prix,Lotus,Jarno Trulli,Heikki Kovalainen,35,222,,,,,,0,
2010,8,Canadian Grand Prix,McLaren,Jenson Button,Lewis Hamilton,30,177,2,1,18.0,25.0,0,0,1
2010,8,Canadian Grand Prix,McLaren,Lewis Hamilton,Jenson Button,25,59,1,2,25.0,18.0,1,1,1
2010,8,Canadian Grand Prix,Mercedes,Michael Schumacher,Nico Rosberg,41,256,11,6,0.0,8.0,0,0,0
2010,8,Canadian Grand Prix,Mercedes,Nico Rosberg,Michael Schumacher,24,77,6,11,8.0,0.0,1,1,1
2010,8,Canadian Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,33,145,5,4,10.0,12.0,0,1,1
2010,8,Canadian Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,22,50,4,5,12.0,10.0,1,0,1
2010,8,Canadian Grand Prix,Renault,Robert Kubica,Vitaly Petrov,25,64,7,17,6.0,0.0,1,1,1
2010,8,Canadian Grand Prix,Renault,Vitaly Petrov,Robert Kubica,25,7,17,7,0.0,6.0,0,0,0
2010,8,Canadian Grand Prix,Sauber,Kamui Kobayashi,Pedro de la Rosa,23,9,,,,,,0,
2010,8,Canadian Grand Prix,Sauber,Pedro de la Rosa,Kamui Kobayashi,39,76,,,,,,1,
2010,8,Canadian Grand Prix,Toro Rosso,Jaime Alguersuari,Sébastien Buemi,20,15,12,8,0.0,4.0,0,0,0
2010,8,Canadian Grand Prix,Toro Rosso,Sébastien Buemi,Jaime Alguersuari,21,24,8,12,4.0,0.0,1,1,1
2010,8,Canadian Grand Prix,Virgin,Lucas di Grassi,Timo Glock,25,7,,,,,,0,
2010,8,Canadian Grand Prix,Virgin,Timo Glock,Lucas di Grassi,28,42,,,,,,1,
2010,8,Canadian Grand Prix,Williams,Nico Hülkenberg,Rubens Barrichello,22,7,13,14,0.0,0.0,1,0,1
2010,8,Canadian Grand Prix,Williams,Rubens Barrichello,Nico Hülkenberg,38,292,14,13,0.0,0.0,0,1,1
2010,9,European Grand Prix,Ferrari,Felipe Massa,Fernando Alonso,29,122,11,8,0.0,4.0,0,0,0
2010,9,European Grand Prix,Ferrari,Fernando Alonso,Felipe Massa,28,147,8,11,4.0,0.0,1,1,1
2010,9,European Grand Prix,Force India,Adrian Sutil,Vitantonio Liuzzi,27,60,6,16,8.0,0.0,1,1,1
2010,9,European Grand Prix,Force India,Vitantonio Liuzzi,Adrian Sutil,29,52,16,6,0.0,8.0,0,0,0
2010,9,European Grand Prix,HRT,Bruno Senna,Karun Chandhok,26,8,20,18,0.0,0.0,0,0,0
2010,9,European Grand Prix,HRT,Karun Chandhok,Bruno Senna,26,8,18,20,0.0,0.0,1,1,1
2010,9,European Grand Prix,Lotus,Heikki Kovalainen,Jarno Trulli,28,59,,,,,,0,
2010,9,European Grand Prix,Lotus,Jarno Trulli,Heikki Kovalainen,35,223,,,,,,1,
2010,9,European Grand Prix,McLaren,Jenson Button,Lewis Hamilton,30,178,3,2,15.0,18.0,0,0,1
2010,9,European Grand Prix,McLaren,Lewis Hamilton,Jenson Button,25,60,2,3,18.0,15.0,1,1,1
2010,9,European Grand Prix,Mercedes,Michael Schumacher,Nico Rosberg,41,257,15,10,0.0,1.0,0,0,0
2010,9,European Grand Prix,Mercedes,Nico Rosberg,Michael Schumacher,25,78,10,15,1.0,0.0,1,1,1
2010,9,European Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,33,146,,,,,,0,
2010,9,European Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,22,51,,,,,,1,
2010,9,European Grand Prix,Renault,Robert Kubica,Vitaly Petrov,25,65,5,14,10.0,0.0,1,1,1
2010,9,European Grand Prix,Renault,Vitaly Petrov,Robert Kubica,25,8,14,5,0.0,10.0,0,0,0
2010,9,European Grand Prix,Sauber,Kamui Kobayashi,Pedro de la Rosa,23,10,7,12,6.0,0.0,1,0,1
2010,9,European Grand Prix,Sauber,Pedro de la Rosa,Kamui Kobayashi,39,77,12,7,0.0,6.0,0,1,0
2010,9,European Grand Prix,Toro Rosso,Jaime Alguersuari,Sébastien Buemi,20,16,13,9,0.0,2.0,0,0,0
2010,9,European Grand Prix,Toro Rosso,Sébastien Buemi,Jaime Alguersuari,21,25,9,13,2.0,0.0,1,1,1
2010,9,European Grand Prix,Virgin,Lucas di Grassi,Timo Glock,25,8,17,19,0.0,0.0,1,1,1
2010,9,European Grand Prix,Virgin,Timo Glock,Lucas di Grassi,28,43,19,17,0.0,0.0,0,0,0
2010,9,European Grand Prix,Williams,Nico Hülkenberg,Rubens Barrichello,22,8,,,,,,1,
2010,9,European Grand Prix,Williams,Rubens Barrichello,Nico Hülkenberg,38,293,,,,,,0,
2010,10,British Grand Prix,Ferrari,Felipe Massa,Fernando Alonso,29,123,15,14,0.0,0.0,0,0,1
2010,10,British Grand Prix,Ferrari,Fernando Alonso,Felipe Massa,28,148,14,15,0.0,0.0,1,1,1
2010,10,British Grand Prix,Force India,Adrian Sutil,Vitantonio Liuzzi,27,61,8,11,4.0,0.0,1,1,1
2010,10,British Grand Prix,Force India,Vitantonio Liuzzi,Adrian Sutil,29,53,11,8,0.0,4.0,0,0,0
2010,10,British Grand Prix,HRT,Karun Chandhok,Sakon Yamamoto,26,9,19,20,0.0,0.0,1,1,1
2010,10,British Grand Prix,HRT,Sakon Yamamoto,Karun Chandhok,28,14,20,19,0.0,0.0,0,0,1
2010,10,British Grand Prix,Lotus,Heikki Kovalainen,Jarno Trulli,28,60,17,16,0.0,0.0,0,1,1
2010,10,British Grand Prix,Lotus,Jarno Trulli,Heikki Kovalainen,35,224,16,17,0.0,0.0,1,0,1
2010,10,British Grand Prix,McLaren,Jenson Button,Lewis Hamilton,30,179,4,2,12.0,18.0,0,0,0
2010,10,British Grand Prix,McLaren,Lewis Hamilton,Jenson Button,25,61,2,4,18.0,12.0,1,1,1
2010,10,British Grand Prix,Mercedes,Michael Schumacher,Nico Rosberg,41,258,9,3,2.0,15.0,0,0,0
2010,10,British Grand Prix,Mercedes,Nico Rosberg,Michael Schumacher,25,79,3,9,15.0,2.0,1,1,1
2010,10,British Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,33,147,1,7,25.0,6.0,1,0,1
2010,10,British Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,23,52,7,1,6.0,25.0,0,1,0
2010,10,British Grand Prix,Renault,Robert Kubica,Vitaly Petrov,25,66,,,,,,1,
2010,10,British Grand Prix,Renault,Vitaly Petrov,Robert Kubica,25,9,,,,,,0,
2010,10,British Grand Prix,Sauber,Kamui Kobayashi,Pedro de la Rosa,23,11,,,,,,0,
2010,10,British Grand Prix,Sauber,Pedro de la Rosa,Kamui Kobayashi,39,78,,,,,,1,
2010,10,British Grand Prix,Toro Rosso,Jaime Alguersuari,Sébastien Buemi,20,17,,,,,,0,
2010,10,British Grand Prix,Toro Rosso,Sébastien Buemi,Jaime Alguersuari,21,26,,,,,,1,
2010,10,British Grand Prix,Virgin,Lucas di Grassi,Timo Glock,25,9,,,,,,0,
2010,10,British Grand Prix,Virgin,Timo Glock,Lucas di Grassi,28,44,,,,,,1,
2010,10,British Grand Prix,Williams,Nico Hülkenberg,Rubens Barrichello,22,9,10,5,1.0,10.0,0,0,0
2010,10,British Grand Prix,Williams,Rubens Barrichello,Nico Hülkenberg,38,294,5,10,10.0,1.0,1,1,1
2010,11,German Grand Prix,Ferrari,Felipe Massa,Fernando Alonso,29,124,2,1,18.0,25.0,0,0,1
2010,11,German Grand Prix,Ferrari,Fernando Alonso,Felipe Massa,28,149,1,2,25.0,18.0,1,1,1
2010,11,German Grand Prix,Force India,Adrian Sutil,Vitantonio Liuzzi,27,62,17,16,0.0,0.0,0,1,1
2010,11,German Grand Prix,Force India,Vitantonio Liuzzi,Adrian Sutil,29,54,16,17,0.0,0.0,1,0,1
2010,11,German Grand Prix,HRT,Bruno Senna,Sakon Yamamoto,26,9,,,,,,1,
2010,11,German Grand Prix,HRT,Sakon Yamamoto,Bruno Senna,28,15,,,,,,0,
2010,11,German Grand Prix,Lotus,Heikki Kovalainen,Jarno Trulli,28,61,,,,,,0,
2010,11,German Grand Prix,Lotus,Jarno Trulli,Heikki Kovalainen,36,225,,,,,,1,
2010,11,German Grand Prix,McLaren,Jenson Button,Lewis Hamilton,30,180,5,4,10.0,12.0,0,1,1
2010,11,German Grand Prix,McLaren,Lewis Hamilton,Jenson Button,25,62,4,5,12.0,10.0,1,0,1
2010,11,German Grand Prix,Mercedes,Michael Schumacher,Nico Rosberg,41,259,9,8,2.0,4.0,0,0,1
2010,11,German Grand Prix,Mercedes,Nico Rosberg,Michael Schumacher,25,80,8,9,4.0,2.0,1,1,1
2010,11,German Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,33,148,6,3,8.0,15.0,0,0,0
2010,11,German Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,23,53,3,6,15.0,8.0,1,1,1
2010,11,German Grand Prix,Renault,Robert Kubica,Vitaly Petrov,25,67,7,10,6.0,1.0,1,1,1
2010,11,German Grand Prix,Renault,Vitaly Petrov,Robert Kubica,25,10,10,7,1.0,6.0,0,0,0
2010,11,German Grand Prix,Sauber,Kamui Kobayashi,Pedro de la Rosa,23,12,11,14,0.0,0.0,1,1,1
2010,11,German Grand Prix,Sauber,Pedro de la Rosa,Kamui Kobayashi,39,79,14,11,0.0,0.0,0,0,0
2010,11,German Grand Prix,Toro Rosso,Jaime Alguersuari,Sébastien Buemi,20,18,,,,,,1,
2010,11,German Grand Prix,Toro Rosso,Sébastien Buemi,Jaime Alguersuari,21,27,,,,,,0,
2010,11,German Grand Prix,Williams,Nico Hülkenberg,Rubens Barrichello,22,10,13,12,0.0,0.0,0,0,1
2010,11,German Grand Prix,Williams,Rubens Barrichello,Nico Hülkenberg,38,295,12,13,0.0,0.0,1,1,1
2010,12,Hungarian Grand Prix,Ferrari,Felipe Massa,Fernando Alonso,29,125,4,2,12.0,18.0,0,0,0
2010,12,Hungarian Grand Prix,Ferrari,Fernando Alonso,Felipe Massa,29,150,2,4,18.0,12.0,1,1,1
2010,12,Hungarian Grand Prix,Force India,Adrian Sutil,Vitantonio Liuzzi,27,63,,,,,,1,
2010,12,Hungarian Grand Prix,Force India,Vitantonio Liuzzi,Adrian Sutil,29,55,,,,,,0,
2010,12,Hungarian Grand Prix,HRT,Bruno Senna,Sakon Yamamoto,26,10,17,19,0.0,0.0,1,1,1
2010,12,Hungarian Grand Prix,HRT,Sakon Yamamoto,Bruno Senna,28,16,19,17,0.0,0.0,0,0,0
2010,12,Hungarian Grand Prix,Lotus,Heikki Kovalainen,Jarno Trulli,28,62,14,15,0.0,0.0,1,1,1
2010,12,Hungarian Grand Prix,Lotus,Jarno Trulli,Heikki Kovalainen,36,226,15,14,0.0,0.0,0,0,1
2010,12,Hungarian Grand Prix,McLaren,Jenson Button,Lewis Hamilton,30,181,,,,,,0,
2010,12,Hungarian Grand Prix,McLaren,Lewis Hamilton,Jenson Button,25,63,,,,,,1,
2010,12,Hungarian Grand Prix,Mercedes,Michael Schumacher,Nico Rosberg,41,260,,,,,,0,
2010,12,Hungarian Grand Prix,Mercedes,Nico Rosberg,Michael Schumacher,25,81,,,,,,1,
2010,12,Hungarian Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,33,149,1,3,25.0,15.0,1,0,1
2010,12,Hungarian Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,23,54,3,1,15.0,25.0,0,1,0
2010,12,Hungarian Grand Prix,Renault,Robert Kubica,Vitaly Petrov,25,68,,,,,,0,
2010,12,Hungarian Grand Prix,Renault,Vitaly Petrov,Robert Kubica,25,11,,,,,,1,
2010,12,Hungarian Grand Prix,Sauber,Kamui Kobayashi,Pedro de la Rosa,23,13,9,7,2.0,6.0,0,0,0
2010,12,Hungarian Grand Prix,Sauber,Pedro de la Rosa,Kamui Kobayashi,39,80,7,9,6.0,2.0,1,1,1
2010,12,Hungarian Grand Prix,Toro Rosso,Jaime Alguersuari,Sébastien Buemi,20,19,,,,,,0,
2010,12,Hungarian Grand Prix,Toro Rosso,Sébastien Buemi,Jaime Alguersuari,21,28,,,,,,1,
2010,12,Hungarian Grand Prix,Virgin,Lucas di Grassi,Timo Glock,25,11,18,16,0.0,0.0,0,0,0
2010,12,Hungarian Grand Prix,Virgin,Timo Glock,Lucas di Grassi,28,46,16,18,0.0,0.0,1,1,1
2010,12,Hungarian Grand Prix,Williams,Nico Hülkenberg,Rubens Barrichello,22,11,6,10,8.0,1.0,1,1,1
2010,12,Hungarian Grand Prix,Williams,Rubens Barrichello,Nico Hülkenberg,38,296,10,6,1.0,8.0,0,0,0
2010,13,Belgian Grand Prix,Ferrari,Felipe Massa,Fernando Alonso,29,126,,,,,,1,
2010,13,Belgian Grand Prix,Ferrari,Fernando Alonso,Felipe Massa,29,151,,,,,,0,
2010,13,Belgian Grand Prix,Force India,Adrian Sutil,Vitantonio Liuzzi,27,64,5,10,10.0,1.0,1,1,1
2010,13,Belgian Grand Prix,Force India,Vitantonio Liuzzi,Adrian Sutil,30,56,10,5,1.0,10.0,0,0,0
2010,13,Belgian Grand Prix,HRT,Bruno Senna,Sakon Yamamoto,26,11,,,,,,1,
2010,13,Belgian Grand Prix,HRT,Sakon Yamamoto,Bruno Senna,28,17,,,,,,0,
2010,13,Belgian Grand Prix,Lotus,Heikki Kovalainen,Jarno Trulli,28,63,16,19,0.0,0.0,1,1,1
2010,13,Belgian Grand Prix,Lotus,Jarno Trulli,Heikki Kovalainen,36,227,19,16,0.0,0.0,0,0,0
2010,13,Belgian Grand Prix,McLaren,Jenson Button,Lewis Hamilton,30,182,,,,,,0,
2010,13,Belgian Grand Prix,McLaren,Lewis Hamilton,Jenson Button,25,64,,,,,,1,
2010,13,Belgian Grand Prix,Mercedes,Michael Schumacher,Nico Rosberg,41,261,7,6,6.0,8.0,0,1,1
2010,13,Belgian Grand Prix,Mercedes,Nico Rosberg,Michael Schumacher,25,82,6,7,8.0,6.0,1,0,1
2010,13,Belgian Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,34,150,2,15,18.0,0.0,1,1,1
2010,13,Belgian Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,23,55,15,2,0.0,18.0,0,0,0
2010,13,Belgian Grand Prix,Renault,Robert Kubica,Vitaly Petrov,25,69,3,9,15.0,2.0,1,,1
2010,13,Belgian Grand Prix,Renault,Vitaly Petrov,Robert Kubica,25,12,9,3,2.0,15.0,0,,0
2010,13,Belgian Grand Prix,Sauber,Kamui Kobayashi,Pedro de la Rosa,23,14,8,11,4.0,0.0,1,1,1
2010,13,Belgian Grand Prix,Sauber,Pedro de la Rosa,Kamui Kobayashi,39,81,11,8,0.0,4.0,0,0,0
2010,13,Belgian Grand Prix,Toro Rosso,Jaime Alguersuari,Sébastien Buemi,20,20,13,12,0.0,0.0,0,1,1
2010,13,Belgian Grand Prix,Toro Rosso,Sébastien Buemi,Jaime Alguersuari,21,29,12,13,0.0,0.0,1,0,1
2010,13,Belgian Grand Prix,Virgin,Lucas di Grassi,Timo Glock,26,12,17,18,0.0,0.0,1,0,1
2010,13,Belgian Grand Prix,Virgin,Timo Glock,Lucas di Grassi,28,47,18,17,0.0,0.0,0,1,1
2010,13,Belgian Grand Prix,Williams,Nico Hülkenberg,Rubens Barrichello,23,12,,,,,,0,
2010,13,Belgian Grand Prix,Williams,Rubens Barrichello,Nico Hülkenberg,38,297,,,,,,1,
2010,14,Italian Grand Prix,Ferrari,Felipe Massa,Fernando Alonso,29,127,3,1,15.0,25.0,0,0,0
2010,14,Italian Grand Prix,Ferrari,Fernando Alonso,Felipe Massa,29,152,1,3,25.0,15.0,1,1,1
2010,14,Italian Grand Prix,Force India,Adrian Sutil,Vitantonio Liuzzi,27,65,16,12,0.0,0.0,0,1,0
2010,14,Italian Grand Prix,Force India,Vitantonio Liuzzi,Adrian Sutil,30,57,12,16,0.0,0.0,1,0,1
2010,14,Italian Grand Prix,HRT,Bruno Senna,Sakon Yamamoto,26,12,,,,,,1,
2010,14,Italian Grand Prix,HRT,Sakon Yamamoto,Bruno Senna,28,18,,,,,,0,
2010,14,Italian Grand Prix,Lotus,Heikki Kovalainen,Jarno Trulli,28,64,,,,,,0,
2010,14,Italian Grand Prix,Lotus,Jarno Trulli,Heikki Kovalainen,36,228,,,,,,1,
2010,14,Italian Grand Prix,McLaren,Jenson Button,Lewis Hamilton,30,183,,,,,,1,
2010,14,Italian Grand Prix,McLaren,Lewis Hamilton,Jenson Button,25,65,,,,,,0,
2010,14,Italian Grand Prix,Mercedes,Michael Schumacher,Nico Rosberg,41,262,9,5,2.0,10.0,0,0,0
2010,14,Italian Grand Prix,Mercedes,Nico Rosberg,Michael Schumacher,25,83,5,9,10.0,2.0,1,1,1
2010,14,Italian Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,34,151,6,4,8.0,12.0,0,1,0
2010,14,Italian Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,23,56,4,6,12.0,8.0,1,0,1
2010,14,Italian Grand Prix,Renault,Robert Kubica,Vitaly Petrov,25,70,8,13,4.0,0.0,1,1,1
2010,14,Italian Grand Prix,Renault,Vitaly Petrov,Robert Kubica,26,13,13,8,0.0,4.0,0,0,0
2010,14,Italian Grand Prix,Sauber,Kamui Kobayashi,Pedro de la Rosa,23,15,,,,,,1,
2010,14,Italian Grand Prix,Sauber,Pedro de la Rosa,Kamui Kobayashi,39,82,,,,,,0,
2010,14,Italian Grand Prix,Toro Rosso,Jaime Alguersuari,Sébastien Buemi,20,21,15,11,0.0,0.0,0,0,0
2010,14,Italian Grand Prix,Toro Rosso,Sébastien Buemi,Jaime Alguersuari,21,30,11,15,0.0,0.0,1,1,1
2010,14,Italian Grand Prix,Virgin,Lucas di Grassi,Timo Glock,26,13,20,17,0.0,0.0,0,0,0
2010,14,Italian Grand Prix,Virgin,Timo Glock,Lucas di Grassi,28,48,17,20,0.0,0.0,1,1,1
2010,14,Italian Grand Prix,Williams,Nico Hülkenberg,Rubens Barrichello,23,13,7,10,6.0,1.0,1,1,1
2010,14,Italian Grand Prix,Williams,Rubens Barrichello,Nico Hülkenberg,38,298,10,7,1.0,6.0,0,0,0
2010,15,Singapore Grand Prix,Ferrari,Felipe Massa,Fernando Alonso,29,128,8,1,4.0,25.0,0,,0
2010,15,Singapore Grand Prix,Ferrari,Fernando Alonso,Felipe Massa,29,153,1,8,25.0,4.0,1,,1
2010,15,Singapore Grand Prix,Force India,Adrian Sutil,Vitantonio Liuzzi,27,66,,,,,,1,
2010,15,Singapore Grand Prix,Force India,Vitantonio Liuzzi,Adrian Sutil,30,58,,,,,,0,
2010,15,Singapore Grand Prix,HRT,Bruno Senna,Christian Klien,26,13,,,,,,0,
2010,15,Singapore Grand Prix,HRT,Christian Klien,Bruno Senna,27,46,,,,,,1,
2010,15,Singapore Grand Prix,Lotus,Heikki Kovalainen,Jarno Trulli,28,65,,,,,,1,
2010,15,Singapore Grand Prix,Lotus,Jarno Trulli,Heikki Kovalainen,36,229,,,,,,0,
2010,15,Singapore Grand Prix,McLaren,Jenson Button,Lewis Hamilton,30,184,,,,,,0,
2010,15,Singapore Grand Prix,McLaren,Lewis Hamilton,Jenson Button,25,66,,,,,,1,
2010,15,Singapore Grand Prix,Mercedes,Michael Schumacher,Nico Rosberg,41,263,13,5,0.0,10.0,0,0,0
2010,15,Singapore Grand Prix,Mercedes,Nico Rosberg,Michael Schumacher,25,84,5,13,10.0,0.0,1,1,1
2010,15,Singapore Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,34,152,3,2,15.0,18.0,0,0,1
2010,15,Singapore Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,23,57,2,3,18.0,15.0,1,1,1
2010,15,Singapore Grand Prix,Renault,Robert Kubica,Vitaly Petrov,25,71,7,11,6.0,0.0,1,1,1
2010,15,Singapore Grand Prix,Renault,Vitaly Petrov,Robert Kubica,26,14,11,7,0.0,6.0,0,0,0
2010,15,Singapore Grand Prix,Sauber,Kamui Kobayashi,Nick Heidfeld,24,16,,,,,,1,
2010,15,Singapore Grand Prix,Sauber,Nick Heidfeld,Kamui Kobayashi,33,167,,,,,,0,
2010,15,Singapore Grand Prix,Toro Rosso,Jaime Alguersuari,Sébastien Buemi,20,22,12,14,0.0,0.0,1,1,1
2010,15,Singapore Grand Prix,Toro Rosso,Sébastien Buemi,Jaime Alguersuari,21,31,14,12,0.0,0.0,0,0,0
2010,15,Singapore Grand Prix,Virgin,Lucas di Grassi,Timo Glock,26,14,,,,,,0,
2010,15,Singapore Grand Prix,Virgin,Timo Glock,Lucas di Grassi,28,49,,,,,,1,
2010,15,Singapore Grand Prix,Williams,Nico Hülkenberg,Rubens Barrichello,23,14,10,6,1.0,8.0,0,0,0
2010,15,Singapore Grand Prix,Williams,Rubens Barrichello,Nico Hülkenberg,38,299,6,10,8.0,1.0,1,1,1
2010,16,Japanese Grand Prix,Ferrari,Felipe Massa,Fernando Alonso,29,129,,,,,,0,
2010,16,Japanese Grand Prix,Ferrari,Fernando Alonso,Felipe Massa,29,154,,,,,,1,
2010,16,Japanese Grand Prix,Force India,Adrian Sutil,Vitantonio Liuzzi,27,67,,,,,,1,
2010,16,Japanese Grand Prix,Force India,Vitantonio Liuzzi,Adrian Sutil,30,59,,,,,,0,
2010,16,Japanese Grand Prix,HRT,Bruno Senna,Sakon Yamamoto,26,14,15,16,0.0,0.0,1,1,1
2010,16,Japanese Grand Prix,HRT,Sakon Yamamoto,Bruno Senna,28,19,16,15,0.0,0.0,0,0,1
2010,16,Japanese Grand Prix,Lotus,Heikki Kovalainen,Jarno Trulli,28,66,12,13,0.0,0.0,1,0,1
2010,16,Japanese Grand Prix,Lotus,Jarno Trulli,Heikki Kovalainen,36,230,13,12,0.0,0.0,0,1,1
2010,16,Japanese Grand Prix,McLaren,Jenson Button,Lewis Hamilton,30,185,4,5,12.0,10.0,1,0,1
2010,16,Japanese Grand Prix,McLaren,Lewis Hamilton,Jenson Button,25,67,5,4,10.0,12.0,0,1,1
2010,16,Japanese Grand Prix,Mercedes,Michael Schumacher,Nico Rosberg,41,264,,,,,,0,
2010,16,Japanese Grand Prix,Mercedes,Nico Rosberg,Michael Schumacher,25,85,,,,,,1,
2010,16,Japanese Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,34,153,2,1,18.0,25.0,0,0,1
2010,16,Japanese Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,23,58,1,2,25.0,18.0,1,1,1
2010,16,Japanese Grand Prix,Renault,Robert Kubica,Vitaly Petrov,25,72,,,,,,1,
2010,16,Japanese Grand Prix,Renault,Vitaly Petrov,Robert Kubica,26,15,,,,,,0,
2010,16,Japanese Grand Prix,Sauber,Kamui Kobayashi,Nick Heidfeld,24,17,7,8,6.0,4.0,1,0,1
2010,16,Japanese Grand Prix,Sauber,Nick Heidfeld,Kamui Kobayashi,33,168,8,7,4.0,6.0,0,1,1
2010,16,Japanese Grand Prix,Toro Rosso,Jaime Alguersuari,Sébastien Buemi,20,23,11,10,0.0,1.0,0,1,1
2010,16,Japanese Grand Prix,Toro Rosso,Sébastien Buemi,Jaime Alguersuari,21,32,10,11,1.0,0.0,1,0,1
2010,16,Japanese Grand Prix,Virgin,Lucas di Grassi,Timo Glock,26,15,,,,,,1,
2010,16,Japanese Grand Prix,Virgin,Timo Glock,Lucas di Grassi,28,50,,,,,,0,
2010,16,Japanese Grand Prix,Williams,Nico Hülkenberg,Rubens Barrichello,23,15,,,,,,0,
2010,16,Japanese Grand Prix,Williams,Rubens Barrichello,Nico Hülkenberg,38,300,,,,,,1,
2010,17,Korean Grand Prix,Ferrari,Felipe Massa,Fernando Alonso,29,130,3,1,15.0,25.0,0,0,0
2010,17,Korean Grand Prix,Ferrari,Fernando Alonso,Felipe Massa,29,155,1,3,25.0,15.0,1,1,1
2010,17,Korean Grand Prix,Force India,Adrian Sutil,Vitantonio Liuzzi,27,68,,,,,,1,
2010,17,Korean Grand Prix,Force India,Vitantonio Liuzzi,Adrian Sutil,30,60,,,,,,0,
2010,17,Korean Grand Prix,HRT,Bruno Senna,Sakon Yamamoto,27,15,14,15,0.0,0.0,1,0,1
2010,17,Korean Grand Prix,HRT,Sakon Yamamoto,Bruno Senna,28,20,15,14,0.0,0.0,0,1,1
2010,17,Korean Grand Prix,Lotus,Heikki Kovalainen,Jarno Trulli,29,67,,,,,,0,
2010,17,Korean Grand Prix,Lotus,Jarno Trulli,Heikki Kovalainen,36,231,,,,,,1,
2010,17,Korean Grand Prix,McLaren,Jenson Button,Lewis Hamilton,30,186,12,2,0.0,18.0,0,0,0
2010,17,Korean Grand Prix,McLaren,Lewis Hamilton,Jenson Button,25,68,2,12,18.0,0.0,1,1,1
2010,17,Korean Grand Prix,Mercedes,Michael Schumacher,Nico Rosberg,41,265,,,,,,0,
2010,17,Korean Grand Prix,Mercedes,Nico Rosberg,Michael Schumacher,25,86,,,,,,1,
2010,17,Korean Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,34,154,,,,,,0,
2010,17,Korean Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,23,59,,,,,,1,
2010,17,Korean Grand Prix,Renault,Robert Kubica,Vitaly Petrov,25,73,,,,,,1,
2010,17,Korean Grand Prix,Renault,Vitaly Petrov,Robert Kubica,26,16,,,,,,0,
2010,17,Korean Grand Prix,Sauber,Kamui Kobayashi,Nick Heidfeld,24,18,8,9,4.0,2.0,1,1,1
2010,17,Korean Grand Prix,Sauber,Nick Heidfeld,Kamui Kobayashi,33,169,9,8,2.0,4.0,0,0,1
2010,17,Korean Grand Prix,Toro Rosso,Jaime Alguersuari,Sébastien Buemi,20,24,,,,,,1,
2010,17,Korean Grand Prix,Toro Rosso,Sébastien Buemi,Jaime Alguersuari,21,33,,,,,,0,
2010,17,Korean Grand Prix,Virgin,Lucas di Grassi,Timo Glock,26,16,,,,,,0,
2010,17,Korean Grand Prix,Virgin,Timo Glock,Lucas di Grassi,28,51,,,,,,1,
2010,17,Korean Grand Prix,Williams,Nico Hülkenberg,Rubens Barrichello,23,16,10,7,1.0,6.0,0,0,0
2010,17,Korean Grand Prix,Williams,Rubens Barrichello,Nico Hülkenberg,38,301,7,10,6.0,1.0,1,1,1
2010,18,Brazilian Grand Prix,Ferrari,Felipe Massa,Fernando Alonso,29,131,15,3,0.0,15.0,0,0,0
2010,18,Brazilian Grand Prix,Ferrari,Fernando Alonso,Felipe Massa,29,156,3,15,15.0,0.0,1,1,1
2010,18,Brazilian Grand Prix,Force India,Adrian Sutil,Vitantonio Liuzzi,27,69,,,,,,0,
2010,18,Brazilian Grand Prix,Force India,Vitantonio Liuzzi,Adrian Sutil,30,61,,,,,,1,
2010,18,Brazilian Grand Prix,HRT,Bruno Senna,Christian Klien,27,16,21,22,0.0,0.0,1,0,1
2010,18,Brazilian Grand Prix,HRT,Christian Klien,Bruno Senna,27,47,22,21,0.0,0.0,0,1,1
2010,18,Brazilian Grand Prix,Lotus,Heikki Kovalainen,Jarno Trulli,29,68,18,19,0.0,0.0,1,0,1
2010,18,Brazilian Grand Prix,Lotus,Jarno Trulli,Heikki Kovalainen,36,232,19,18,0.0,0.0,0,1,1
2010,18,Brazilian Grand Prix,McLaren,Jenson Button,Lewis Hamilton,30,187,5,4,10.0,12.0,0,0,1
2010,18,Brazilian Grand Prix,McLaren,Lewis Hamilton,Jenson Button,25,69,4,5,12.0,10.0,1,1,1
2010,18,Brazilian Grand Prix,Mercedes,Michael Schumacher,Nico Rosberg,41,266,7,6,6.0,8.0,0,1,1
2010,18,Brazilian Grand Prix,Mercedes,Nico Rosberg,Michael Schumacher,25,87,6,7,8.0,6.0,1,0,1
2010,18,Brazilian Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,34,155,2,1,18.0,25.0,0,0,1
2010,18,Brazilian Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,23,60,1,2,25.0,18.0,1,1,1
2010,18,Brazilian Grand Prix,Renault,Robert Kubica,Vitaly Petrov,25,74,9,16,2.0,0.0,1,1,1
2010,18,Brazilian Grand Prix,Renault,Vitaly Petrov,Robert Kubica,26,17,16,9,0.0,2.0,0,0,0
2010,18,Brazilian Grand Prix,Sauber,Kamui Kobayashi,Nick Heidfeld,24,19,10,17,1.0,0.0,1,1,1
2010,18,Brazilian Grand Prix,Sauber,Nick Heidfeld,Kamui Kobayashi,33,170,17,10,0.0,1.0,0,0,0
2010,18,Brazilian Grand Prix,Toro Rosso,Jaime Alguersuari,Sébastien Buemi,20,25,11,13,0.0,0.0,1,1,1
2010,18,Brazilian Grand Prix,Toro Rosso,Sébastien Buemi,Jaime Alguersuari,22,34,13,11,0.0,0.0,0,0,0
2010,18,Brazilian Grand Prix,Virgin,Lucas di Grassi,Timo Glock,26,17,23,20,0.0,0.0,0,0,0
2010,18,Brazilian Grand Prix,Virgin,Timo Glock,Lucas di Grassi,28,52,20,23,0.0,0.0,1,1,1
2010,18,Brazilian Grand Prix,Williams,Nico Hülkenberg,Rubens Barrichello,23,17,8,14,4.0,0.0,1,1,1
2010,18,Brazilian Grand Prix,Williams,Rubens Barrichello,Nico Hülkenberg,38,302,14,8,0.0,4.0,0,0,0
2010,19,Abu Dhabi Grand Prix,Ferrari,Felipe Massa,Fernando Alonso,29,132,10,7,1.0,6.0,0,0,0
2010,19,Abu Dhabi Grand Prix,Ferrari,Fernando Alonso,Felipe Massa,29,157,7,10,6.0,1.0,1,1,1
2010,19,Abu Dhabi Grand Prix,Force India,Adrian Sutil,Vitantonio Liuzzi,27,70,,,,,,1,
2010,19,Abu Dhabi Grand Prix,Force India,Vitantonio Liuzzi,Adrian Sutil,30,62,,,,,,0,
2010,19,Abu Dhabi Grand Prix,HRT,Bruno Senna,Christian Klien,27,17,19,20,0.0,0.0,1,1,1
2010,19,Abu Dhabi Grand Prix,HRT,Christian Klien,Bruno Senna,27,48,20,19,0.0,0.0,0,0,1
2010,19,Abu Dhabi Grand Prix,Lotus,Heikki Kovalainen,Jarno Trulli,29,69,,,,,,0,
2010,19,Abu Dhabi Grand Prix,Lotus,Jarno Trulli,Heikki Kovalainen,36,233,,,,,,1,
2010,19,Abu Dhabi Grand Prix,McLaren,Jenson Button,Lewis Hamilton,30,188,3,2,15.0,18.0,0,0,1
2010,19,Abu Dhabi Grand Prix,McLaren,Lewis Hamilton,Jenson Button,25,70,2,3,18.0,15.0,1,1,1
2010,19,Abu Dhabi Grand Prix,Mercedes,Michael Schumacher,Nico Rosberg,41,267,,,,,,1,
2010,19,Abu Dhabi Grand Prix,Mercedes,Nico Rosberg,Michael Schumacher,25,88,,,,,,0,
2010,19,Abu Dhabi Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,34,156,8,1,4.0,25.0,0,0,0
2010,19,Abu Dhabi Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,23,61,1,8,25.0,4.0,1,1,1
2010,19,Abu Dhabi Grand Prix,Renault,Robert Kubica,Vitaly Petrov,25,75,5,6,10.0,8.0,1,0,1
2010,19,Abu Dhabi Grand Prix,Renault,Vitaly Petrov,Robert Kubica,26,18,6,5,8.0,10.0,0,1,1
2010,19,Abu Dhabi Grand Prix,Sauber,Kamui Kobayashi,Nick Heidfeld,24,20,14,11,0.0,0.0,0,1,0
2010,19,Abu Dhabi Grand Prix,Sauber,Nick Heidfeld,Kamui Kobayashi,33,171,11,14,0.0,0.0,1,0,1
2010,19,Abu Dhabi Grand Prix,Toro Rosso,Jaime Alguersuari,Sébastien Buemi,20,26,9,15,2.0,0.0,1,1,1
2010,19,Abu Dhabi Grand Prix,Toro Rosso,Sébastien Buemi,Jaime Alguersuari,22,35,15,9,0.0,2.0,0,0,0
2010,19,Abu Dhabi Grand Prix,Virgin,Lucas di Grassi,Timo Glock,26,18,,,,,,0,
2010,19,Abu Dhabi Grand Prix,Virgin,Timo Glock,Lucas di Grassi,28,53,,,,,,1,
2010,19,Abu Dhabi Grand Prix,Williams,Nico Hülkenberg,Rubens Barrichello,23,18,16,12,0.0,0.0,0,0,0
2010,19,Abu Dhabi Grand Prix,Williams,Rubens Barrichello,Nico Hülkenberg,38,303,12,16,0.0,0.0,1,1,1
2011,1,Australian Grand Prix,Ferrari,Felipe Massa,Fernando Alonso,29,133,7,4,6.0,12.0,0,0,0
2011,1,Australian Grand Prix,Ferrari,Fernando Alonso,Felipe Massa,29,158,4,7,12.0,6.0,1,1,1
2011,1,Australian Grand Prix,Force India,Adrian Sutil,Paul di Resta,28,71,9,10,2.0,1.0,1,0,1
2011,1,Australian Grand Prix,Force India,Paul di Resta,Adrian Sutil,24,0,10,9,1.0,2.0,0,1,1
2011,1,Australian Grand Prix,Lotus,Heikki Kovalainen,Jarno Trulli,29,70,,,,,,1,
2011,1,Australian Grand Prix,Lotus,Jarno Trulli,Heikki Kovalainen,36,234,,,,,,0,
2011,1,Australian Grand Prix,McLaren,Jenson Button,Lewis Hamilton,31,189,6,2,8.0,18.0,0,0,0
2011,1,Australian Grand Prix,McLaren,Lewis Hamilton,Jenson Button,26,71,2,6,18.0,8.0,1,1,1
2011,1,Australian Grand Prix,Mercedes,Michael Schumacher,Nico Rosberg,42,268,,,,,,0,
2011,1,Australian Grand Prix,Mercedes,Nico Rosberg,Michael Schumacher,25,89,,,,,,1,
2011,1,Australian Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,34,157,5,1,10.0,25.0,0,0,0
2011,1,Australian Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,23,62,1,5,25.0,10.0,1,1,1
2011,1,Australian Grand Prix,Renault,Nick Heidfeld,Vitaly Petrov,33,172,12,3,0.0,15.0,0,0,0
2011,1,Australian Grand Prix,Renault,Vitaly Petrov,Nick Heidfeld,26,19,3,12,15.0,0.0,1,1,1
2011,1,Australian Grand Prix,Sauber,Kamui Kobayashi,Sergio Pérez,24,21,,,,,,1,
2011,1,Australian Grand Prix,Sauber,Sergio Pérez,Kamui Kobayashi,21,0,,,,,,0,
2011,1,Australian Grand Prix,Toro Rosso,Jaime Alguersuari,Sébastien Buemi,21,27,11,8,0.0,4.0,0,0,0
2011,1,Australian Grand Prix,Toro Rosso,Sébastien Buemi,Jaime Alguersuari,22,36,8,11,4.0,0.0,1,1,1
2011,1,Australian Grand Prix,Virgin,Jérôme d'Ambrosio,Timo Glock,25,0,14,15,0.0,0.0,1,0,1
2011,1,Australian Grand Prix,Virgin,Timo Glock,Jérôme d'Ambrosio,29,54,15,14,0.0,0.0,0,1,1
2011,1,Australian Grand Prix,Williams,Pastor Maldonado,Rubens Barrichello,26,0,,,,,,1,
2011,1,Australian Grand Prix,Williams,Rubens Barrichello,Pastor Maldonado,38,304,,,,,,0,
2011,2,Malaysian Grand Prix,Ferrari,Felipe Massa,Fernando Alonso,29,134,5,6,10.0,8.0,1,0,1
2011,2,Malaysian Grand Prix,Ferrari,Fernando Alonso,Felipe Massa,29,159,6,5,8.0,10.0,0,1,1
2011,2,Malaysian Grand Prix,Force India,Adrian Sutil,Paul di Resta,28,72,11,10,0.0,1.0,0,0,1
2011,2,Malaysian Grand Prix,Force India,Paul di Resta,Adrian Sutil,24,1,10,11,1.0,0.0,1,1,1
2011,2,Malaysian Grand Prix,HRT,Narain Karthikeyan,Vitantonio Liuzzi,34,19,23,18,0.0,0.0,0,0,0
2011,2,Malaysian Grand Prix,HRT,Vitantonio Liuzzi,Narain Karthikeyan,30,63,18,23,0.0,0.0,1,1,1
2011,2,Malaysian Grand Prix,Lotus,Heikki Kovalainen,Jarno Trulli,29,71,,,,,,1,
2011,2,Malaysian Grand Prix,Lotus,Jarno Trulli,Heikki Kovalainen,36,235,,,,,,0,
2011,2,Malaysian Grand Prix,McLaren,Jenson Button,Lewis Hamilton,31,190,2,8,18.0,4.0,1,0,1
2011,2,Malaysian Grand Prix,McLaren,Lewis Hamilton,Jenson Button,26,72,8,2,4.0,18.0,0,1,0
2011,2,Malaysian Grand Prix,Mercedes,Michael Schumacher,Nico Rosberg,42,269,9,12,2.0,0.0,1,0,1
2011,2,Malaysian Grand Prix,Mercedes,Nico Rosberg,Michael Schumacher,25,90,12,9,0.0,2.0,0,1,0
2011,2,Malaysian Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,34,158,4,1,12.0,25.0,0,0,0
2011,2,Malaysian Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,23,63,1,4,25.0,12.0,1,1,1
2011,2,Malaysian Grand Prix,Renault,Nick Heidfeld,Vitaly Petrov,33,173,,,,,,1,
2011,2,Malaysian Grand Prix,Renault,Vitaly Petrov,Nick Heidfeld,26,20,,,,,,0,
2011,2,Malaysian Grand Prix,Sauber,Kamui Kobayashi,Sergio Pérez,24,22,,,,,,1,
2011,2,Malaysian Grand Prix,Sauber,Sergio Pérez,Kamui Kobayashi,21,1,,,,,,0,
2011,2,Malaysian Grand Prix,Toro Rosso,Jaime Alguersuari,Sébastien Buemi,21,28,14,13,0.0,0.0,0,0,1
2011,2,Malaysian Grand Prix,Toro Rosso,Sébastien Buemi,Jaime Alguersuari,22,37,13,14,0.0,0.0,1,1,1
2011,2,Malaysian Grand Prix,Virgin,Jérôme d'Ambrosio,Timo Glock,25,1,,,,,,0,
2011,2,Malaysian Grand Prix,Virgin,Timo Glock,Jérôme d'Ambrosio,29,55,,,,,,1,
2011,2,Malaysian Grand Prix,Williams,Pastor Maldonado,Rubens Barrichello,26,1,,,,,,0,
2011,2,Malaysian Grand Prix,Williams,Rubens Barrichello,Pastor Maldonado,38,305,,,,,,1,
2011,3,Chinese Grand Prix,Ferrari,Felipe Massa,Fernando Alonso,29,135,6,7,8.0,6.0,1,0,1
2011,3,Chinese Grand Prix,Ferrari,Fernando Alonso,Felipe Massa,29,160,7,6,6.0,8.0,0,1,1
2011,3,Chinese Grand Prix,Force India,Adrian Sutil,Paul di Resta,28,73,15,11,0.0,0.0,0,0,0
2011,3,Chinese Grand Prix,Force India,Paul di Resta,Adrian Sutil,25,2,11,15,0.0,0.0,1,1,1
2011,3,Chinese Grand Prix,HRT,Narain Karthikeyan,Vitantonio Liuzzi,34,20,23,22,0.0,0.0,0,0,1
2011,3,Chinese Grand Prix,HRT,Vitantonio Liuzzi,Narain Karthikeyan,30,64,22,23,0.0,0.0,1,1,1
2011,3,Chinese Grand Prix,Lotus,Heikki Kovalainen,Jarno Trulli,29,72,16,19,0.0,0.0,1,1,1
2011,3,Chinese Grand Prix,Lotus,Jarno Trulli,Heikki Kovalainen,36,236,19,16,0.0,0.0,0,0,0
2011,3,Chinese Grand Prix,McLaren,Jenson Button,Lewis Hamilton,31,191,4,1,12.0,25.0,0,1,0
2011,3,Chinese Grand Prix,McLaren,Lewis Hamilton,Jenson Button,26,73,1,4,25.0,12.0,1,0,1
2011,3,Chinese Grand Prix,Mercedes,Michael Schumacher,Nico Rosberg,42,270,8,5,4.0,10.0,0,0,0
2011,3,Chinese Grand Prix,Mercedes,Nico Rosberg,Michael Schumacher,25,91,5,8,10.0,4.0,1,1,1
2011,3,Chinese Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,34,159,3,2,15.0,18.0,0,0,1
2011,3,Chinese Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,23,64,2,3,18.0,15.0,1,1,1
2011,3,Chinese Grand Prix,Renault,Nick Heidfeld,Vitaly Petrov,33,174,12,9,0.0,2.0,0,0,0
2011,3,Chinese Grand Prix,Renault,Vitaly Petrov,Nick Heidfeld,26,21,9,12,2.0,0.0,1,1,1
2011,3,Chinese Grand Prix,Sauber,Kamui Kobayashi,Sergio Pérez,24,23,10,17,1.0,0.0,1,0,1
2011,3,Chinese Grand Prix,Sauber,Sergio Pérez,Kamui Kobayashi,21,2,17,10,0.0,1.0,0,1,0
2011,3,Chinese Grand Prix,Toro Rosso,Jaime Alguersuari,Sébastien Buemi,21,29,,,,,,1,
2011,3,Chinese Grand Prix,Toro Rosso,Sébastien Buemi,Jaime Alguersuari,22,38,,,,,,0,
2011,3,Chinese Grand Prix,Virgin,Jérôme d'Ambrosio,Timo Glock,25,2,20,21,0.0,0.0,1,1,1
2011,3,Chinese Grand Prix,Virgin,Timo Glock,Jérôme d'Ambrosio,29,56,21,20,0.0,0.0,0,0,1
2011,3,Chinese Grand Prix,Williams,Pastor Maldonado,Rubens Barrichello,26,2,18,13,0.0,0.0,0,0,0
2011,3,Chinese Grand Prix,Williams,Rubens Barrichello,Pastor Maldonado,38,306,13,18,0.0,0.0,1,1,1
2011,4,Turkish Grand Prix,Ferrari,Felipe Massa,Fernando Alonso,30,136,11,3,0.0,15.0,0,0,0
2011,4,Turkish Grand Prix,Ferrari,Fernando Alonso,Felipe Massa,29,161,3,11,15.0,0.0,1,1,1
2011,4,Turkish Grand Prix,Force India,Adrian Sutil,Paul di Resta,28,74,,,,,,1,
2011,4,Turkish Grand Prix,Force India,Paul di Resta,Adrian Sutil,25,3,,,,,,0,
2011,4,Turkish Grand Prix,HRT,Narain Karthikeyan,Vitantonio Liuzzi,34,21,21,22,0.0,0.0,1,0,1
2011,4,Turkish Grand Prix,HRT,Vitantonio Liuzzi,Narain Karthikeyan,30,65,22,21,0.0,0.0,0,1,1
2011,4,Turkish Grand Prix,Lotus,Heikki Kovalainen,Jarno Trulli,29,73,19,18,0.0,0.0,0,1,1
2011,4,Turkish Grand Prix,Lotus,Jarno Trulli,Heikki Kovalainen,36,237,18,19,0.0,0.0,1,0,1
2011,4,Turkish Grand Prix,McLaren,Jenson Button,Lewis Hamilton,31,192,6,4,8.0,12.0,0,0,0
2011,4,Turkish Grand Prix,McLaren,Lewis Hamilton,Jenson Button,26,74,4,6,12.0,8.0,1,1,1
2011,4,Turkish Grand Prix,Mercedes,Michael Schumacher,Nico Rosberg,42,271,12,5,0.0,10.0,0,0,0
2011,4,Turkish Grand Prix,Mercedes,Nico Rosberg,Michael Schumacher,25,92,5,12,10.0,0.0,1,1,1
2011,4,Turkish Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,34,160,2,1,18.0,25.0,0,0,1
2011,4,Turkish Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,23,65,1,2,25.0,18.0,1,1,1
2011,4,Turkish Grand Prix,Renault,Nick Heidfeld,Vitaly Petrov,33,175,7,8,6.0,4.0,1,0,1
2011,4,Turkish Grand Prix,Renault,Vitaly Petrov,Nick Heidfeld,26,22,8,7,4.0,6.0,0,1,1
2011,4,Turkish Grand Prix,Sauber,Kamui Kobayashi,Sergio Pérez,24,24,10,14,1.0,0.0,1,,1
2011,4,Turkish Grand Prix,Sauber,Sergio Pérez,Kamui Kobayashi,21,3,14,10,0.0,1.0,0,,0
2011,4,Turkish Grand Prix,Toro Rosso,Jaime Alguersuari,Sébastien Buemi,21,30,16,9,0.0,2.0,0,0,0
2011,4,Turkish Grand Prix,Toro Rosso,Sébastien Buemi,Jaime Alguersuari,22,39,9,16,2.0,0.0,1,1,1
2011,4,Turkish Grand Prix,Virgin,Jérôme d'Ambrosio,Timo Glock,25,3,,,,,,1,
2011,4,Turkish Grand Prix,Virgin,Timo Glock,Jérôme d'Ambrosio,29,57,,,,,,0,
2011,4,Turkish Grand Prix,Williams,Pastor Maldonado,Rubens Barrichello,26,3,17,15,0.0,0.0,0,0,0
2011,4,Turkish Grand Prix,Williams,Rubens Barrichello,Pastor Maldonado,38,307,15,17,0.0,0.0,1,1,1
2011,5,Spanish Grand Prix,Ferrari,Felipe Massa,Fernando Alonso,30,137,,,,,,0,
2011,5,Spanish Grand Prix,Ferrari,Fernando Alonso,Felipe Massa,29,162,,,,,,1,
2011,5,Spanish Grand Prix,Force India,Adrian Sutil,Paul di Resta,28,75,13,12,0.0,0.0,0,0,1
2011,5,Spanish Grand Prix,Force India,Paul di Resta,Adrian Sutil,25,4,12,13,0.0,0.0,1,1,1
2011,5,Spanish Grand Prix,HRT,Narain Karthikeyan,Vitantonio Liuzzi,34,22,,,,,,0,
2011,5,Spanish Grand Prix,HRT,Vitantonio Liuzzi,Narain Karthikeyan,30,66,,,,,,1,
2011,5,Spanish Grand Prix,Lotus,Heikki Kovalainen,Jarno Trulli,29,74,,,,,,1,
2011,5,Spanish Grand Prix,Lotus,Jarno Trulli,Heikki Kovalainen,36,238,,,,,,0,
2011,5,Spanish Grand Prix,McLaren,Jenson Button,Lewis Hamilton,31,193,3,2,15.0,18.0,0,0,1
2011,5,Spanish Grand Prix,McLaren,Lewis Hamilton,Jenson Button,26,75,2,3,18.0,15.0,1,1,1
2011,5,Spanish Grand Prix,Mercedes,Michael Schumacher,Nico Rosberg,42,272,6,7,8.0,6.0,1,0,1
2011,5,Spanish Grand Prix,Mercedes,Nico Rosberg,Michael Schumacher,25,93,7,6,6.0,8.0,0,1,1
2011,5,Spanish Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,34,161,4,1,12.0,25.0,0,1,0
2011,5,Spanish Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,23,66,1,4,25.0,12.0,1,0,1
2011,5,Spanish Grand Prix,Renault,Nick Heidfeld,Vitaly Petrov,34,176,8,11,4.0,0.0,1,,1
2011,5,Spanish Grand Prix,Renault,Vitaly Petrov,Nick Heidfeld,26,23,11,8,0.0,4.0,0,,0
2011,5,Spanish Grand Prix,Sauber,Kamui Kobayashi,Sergio Pérez,24,25,10,9,1.0,2.0,0,0,1
2011,5,Spanish Grand Prix,Sauber,Sergio Pérez,Kamui Kobayashi,21,4,9,10,2.0,1.0,1,1,1
2011,5,Spanish Grand Prix,Toro Rosso,Jaime Alguersuari,Sébastien Buemi,21,31,16,14,0.0,0.0,0,0,0
2011,5,Spanish Grand Prix,Toro Rosso,Sébastien Buemi,Jaime Alguersuari,22,40,14,16,0.0,0.0,1,1,1
2011,5,Spanish Grand Prix,Virgin,Jérôme d'Ambrosio,Timo Glock,25,4,20,19,0.0,0.0,0,0,1
2011,5,Spanish Grand Prix,Virgin,Timo Glock,Jérôme d'Ambrosio,29,57,19,20,0.0,0.0,1,1,1
2011,5,Spanish Grand Prix,Williams,Pastor Maldonado,Rubens Barrichello,26,4,15,17,0.0,0.0,1,1,1
2011,5,Spanish Grand Prix,Williams,Rubens Barrichello,Pastor Maldonado,38,308,17,15,0.0,0.0,0,0,0
2011,6,Monaco Grand Prix,Ferrari,Felipe Massa,Fernando Alonso,30,138,,,,,,0,
2011,6,Monaco Grand Prix,Ferrari,Fernando Alonso,Felipe Massa,29,163,,,,,,1,
2011,6,Monaco Grand Prix,Force India,Adrian Sutil,Paul di Resta,28,76,7,12,6.0,0.0,1,0,1
2011,6,Monaco Grand Prix,Force India,Paul di Resta,Adrian Sutil,25,5,12,7,0.0,6.0,0,1,0
2011,6,Monaco Grand Prix,HRT,Narain Karthikeyan,Vitantonio Liuzzi,34,23,17,16,0.0,0.0,0,,1
2011,6,Monaco Grand Prix,HRT,Vitantonio Liuzzi,Narain Karthikeyan,30,67,16,17,0.0,0.0,1,,1
2011,6,Monaco Grand Prix,Lotus,Heikki Kovalainen,Jarno Trulli,29,75,14,13,0.0,0.0,0,1,1
2011,6,Monaco Grand Prix,Lotus,Jarno Trulli,Heikki Kovalainen,36,239,13,14,0.0,0.0,1,0,1
2011,6,Monaco Grand Prix,McLaren,Jenson Button,Lewis Hamilton,31,194,3,6,15.0,8.0,1,1,1
2011,6,Monaco Grand Prix,McLaren,Lewis Hamilton,Jenson Button,26,76,6,3,8.0,15.0,0,0,0
2011,6,Monaco Grand Prix,Mercedes,Michael Schumacher,Nico Rosberg,42,273,,,,,,1,
2011,6,Monaco Grand Prix,Mercedes,Nico Rosberg,Michael Schumacher,25,94,,,,,,0,
2011,6,Monaco Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,34,162,4,1,12.0,25.0,0,0,0
2011,6,Monaco Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,23,67,1,4,25.0,12.0,1,1,1
2011,6,Monaco Grand Prix,Renault,Nick Heidfeld,Vitaly Petrov,34,177,,,,,,0,
2011,6,Monaco Grand Prix,Renault,Vitaly Petrov,Nick Heidfeld,26,24,,,,,,1,
2011,6,Monaco Grand Prix,Sauber,Kamui Kobayashi,Sergio Pérez,24,26,,,,,,0,
2011,6,Monaco Grand Prix,Sauber,Sergio Pérez,Kamui Kobayashi,21,5,,,,,,1,
2011,6,Monaco Grand Prix,Toro Rosso,Jaime Alguersuari,Sébastien Buemi,21,32,,,,,,0,
2011,6,Monaco Grand Prix,Toro Rosso,Sébastien Buemi,Jaime Alguersuari,22,41,,,,,,1,
2011,6,Monaco Grand Prix,Virgin,Jérôme d'Ambrosio,Timo Glock,25,5,,,,,,0,
2011,6,Monaco Grand Prix,Virgin,Timo Glock,Jérôme d'Ambrosio,29,58,,,,,,1,
2011,6,Monaco Grand Prix,Williams,Pastor Maldonado,Rubens Barrichello,26,5,,,,,,1,
2011,6,Monaco Grand Prix,Williams,Rubens Barrichello,Pastor Maldonado,39,309,,,,,,0,
2011,7,Canadian Grand Prix,Ferrari,Felipe Massa,Fernando Alonso,30,139,,,,,,0,
2011,7,Canadian Grand Prix,Ferrari,Fernando Alonso,Felipe Massa,29,164,,,,,,1,
2011,7,Canadian Grand Prix,Force India,Adrian Sutil,Paul di Resta,28,77,,,,,,0,
2011,7,Canadian Grand Prix,Force India,Paul di Resta,Adrian Sutil,25,6,,,,,,1,
2011,7,Canadian Grand Prix,HRT,Narain Karthikeyan,Vitantonio Liuzzi,34,24,17,13,0.0,0.0,0,0,0
2011,7,Canadian Grand Prix,HRT,Vitantonio Liuzzi,Narain Karthikeyan,30,68,13,17,0.0,0.0,1,1,1
2011,7,Canadian Grand Prix,Lotus,Heikki Kovalainen,Jarno Trulli,29,76,,,,,,0,
2011,7,Canadian Grand Prix,Lotus,Jarno Trulli,Heikki Kovalainen,36,240,,,,,,1,
2011,7,Canadian Grand Prix,McLaren,Jenson Button,Lewis Hamilton,31,195,,,,,,0,
2011,7,Canadian Grand Prix,McLaren,Lewis Hamilton,Jenson Button,26,77,,,,,,1,
2011,7,Canadian Grand Prix,Mercedes,Michael Schumacher,Nico Rosberg,42,274,4,11,12.0,0.0,1,0,1
2011,7,Canadian Grand Prix,Mercedes,Nico Rosberg,Michael Schumacher,25,95,11,4,0.0,12.0,0,1,0
2011,7,Canadian Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,34,163,3,2,15.0,18.0,0,0,1
2011,7,Canadian Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,23,68,2,3,18.0,15.0,1,1,1
2011,7,Canadian Grand Prix,Renault,Nick Heidfeld,Vitaly Petrov,34,178,,,,,,1,
2011,7,Canadian Grand Prix,Renault,Vitaly Petrov,Nick Heidfeld,26,25,,,,,,0,
2011,7,Canadian Grand Prix,Sauber,Kamui Kobayashi,Pedro de la Rosa,24,27,7,12,6.0,0.0,1,1,1
2011,7,Canadian Grand Prix,Sauber,Pedro de la Rosa,Kamui Kobayashi,40,83,12,7,0.0,6.0,0,0,0
2011,7,Canadian Grand Prix,Toro Rosso,Jaime Alguersuari,Sébastien Buemi,21,33,8,10,4.0,1.0,1,0,1
2011,7,Canadian Grand Prix,Toro Rosso,Sébastien Buemi,Jaime Alguersuari,22,42,10,8,1.0,4.0,0,1,0
2011,7,Canadian Grand Prix,Virgin,Jérôme d'Ambrosio,Timo Glock,25,6,14,15,0.0,0.0,1,0,1
2011,7,Canadian Grand Prix,Virgin,Timo Glock,Jérôme d'Ambrosio,29,59,15,14,0.0,0.0,0,1,1
2011,7,Canadian Grand Prix,Williams,Pastor Maldonado,Rubens Barrichello,26,6,,,,,,1,
2011,7,Canadian Grand Prix,Williams,Rubens Barrichello,Pastor Maldonado,39,310,,,,,,0,
2011,8,European Grand Prix,Ferrari,Felipe Massa,Fernando Alonso,30,140,5,2,10.0,18.0,0,0,0
2011,8,European Grand Prix,Ferrari,Fernando Alonso,Felipe Massa,29,165,2,5,18.0,10.0,1,1,1
2011,8,European Grand Prix,Force India,Adrian Sutil,Paul di Resta,28,78,9,14,2.0,0.0,1,1,1
2011,8,European Grand Prix,Force India,Paul di Resta,Adrian Sutil,25,7,14,9,0.0,2.0,0,0,0
2011,8,European Grand Prix,HRT,Narain Karthikeyan,Vitantonio Liuzzi,34,25,24,23,0.0,0.0,0,0,1
2011,8,European Grand Prix,HRT,Vitantonio Liuzzi,Narain Karthikeyan,30,69,23,24,0.0,0.0,1,1,1
2011,8,European Grand Prix,Lotus,Heikki Kovalainen,Jarno Trulli,29,77,19,20,0.0,0.0,1,1,1
2011,8,European Grand Prix,Lotus,Jarno Trulli,Heikki Kovalainen,36,241,20,19,0.0,0.0,0,0,1
2011,8,European Grand Prix,McLaren,Jenson Button,Lewis Hamilton,31,196,6,4,8.0,12.0,0,0,0
2011,8,European Grand Prix,McLaren,Lewis Hamilton,Jenson Button,26,78,4,6,12.0,8.0,1,1,1
2011,8,European Grand Prix,Mercedes,Michael Schumacher,Nico Rosberg,42,275,17,7,0.0,6.0,0,0,0
2011,8,European Grand Prix,Mercedes,Nico Rosberg,Michael Schumacher,25,96,7,17,6.0,0.0,1,1,1
2011,8,European Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,34,164,3,1,15.0,25.0,0,0,0
2011,8,European Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,23,69,1,3,25.0,15.0,1,1,1
2011,8,European Grand Prix,Renault,Nick Heidfeld,Vitaly Petrov,34,179,10,15,1.0,0.0,1,1,1
2011,8,European Grand Prix,Renault,Vitaly Petrov,Nick Heidfeld,26,26,15,10,0.0,1.0,0,0,0
2011,8,European Grand Prix,Sauber,Kamui Kobayashi,Sergio Pérez,24,28,16,11,0.0,0.0,0,1,0
2011,8,European Grand Prix,Sauber,Sergio Pérez,Kamui Kobayashi,21,5,11,16,0.0,0.0,1,0,1
2011,8,European Grand Prix,Toro Rosso,Jaime Alguersuari,Sébastien Buemi,21,34,8,13,4.0,0.0,1,0,1
2011,8,European Grand Prix,Toro Rosso,Sébastien Buemi,Jaime Alguersuari,22,43,13,8,0.0,4.0,0,1,0
2011,8,European Grand Prix,Virgin,Jérôme d'Ambrosio,Timo Glock,25,7,22,21,0.0,0.0,0,0,1
2011,8,European Grand Prix,Virgin,Timo Glock,Jérôme d'Ambrosio,29,60,21,22,0.0,0.0,1,1,1
2011,8,European Grand Prix,Williams,Pastor Maldonado,Rubens Barrichello,26,7,18,12,0.0,0.0,0,0,0
2011,8,European Grand Prix,Williams,Rubens Barrichello,Pastor Maldonado,39,311,12,18,0.0,0.0,1,1,1
2011,9,British Grand Prix,Ferrari,Felipe Massa,Fernando Alonso,30,141,5,1,10.0,25.0,0,0,0
2011,9,British Grand Prix,Ferrari,Fernando Alonso,Felipe Massa,29,166,1,5,25.0,10.0,1,1,1
2011,9,British Grand Prix,Force India,Adrian Sutil,Paul di Resta,28,79,11,15,0.0,0.0,1,0,1
2011,9,British Grand Prix,Force India,Paul di Resta,Adrian Sutil,25,8,15,11,0.0,0.0,0,1,0
2011,9,British Grand Prix,HRT,Daniel Ricciardo,Vitantonio Liuzzi,22,0,19,18,0.0,0.0,0,0,1
2011,9,British Grand Prix,HRT,Vitantonio Liuzzi,Daniel Ricciardo,30,70,18,19,0.0,0.0,1,1,1
2011,9,British Grand Prix,Lotus,Heikki Kovalainen,Jarno Trulli,29,78,,,,,,1,
2011,9,British Grand Prix,Lotus,Jarno Trulli,Heikki Kovalainen,36,242,,,,,,0,
2011,9,British Grand Prix,McLaren,Jenson Button,Lewis Hamilton,31,197,,,,,,1,
2011,9,British Grand Prix,McLaren,Lewis Hamilton,Jenson Button,26,79,,,,,,0,
2011,9,British Grand Prix,Mercedes,Michael Schumacher,Nico Rosberg,42,276,9,6,2.0,8.0,0,0,0
2011,9,British Grand Prix,Mercedes,Nico Rosberg,Michael Schumacher,26,97,6,9,8.0,2.0,1,1,1
2011,9,British Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,34,165,3,2,15.0,18.0,0,1,1
2011,9,British Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,24,70,2,3,18.0,15.0,1,0,1
2011,9,British Grand Prix,Renault,Nick Heidfeld,Vitaly Petrov,34,180,8,12,4.0,0.0,1,0,1
2011,9,British Grand Prix,Renault,Vitaly Petrov,Nick Heidfeld,26,27,12,8,0.0,4.0,0,1,0
2011,9,British Grand Prix,Sauber,Kamui Kobayashi,Sergio Pérez,24,29,,,,,,1,
2011,9,British Grand Prix,Sauber,Sergio Pérez,Kamui Kobayashi,21,6,,,,,,0,
2011,9,British Grand Prix,Toro Rosso,Jaime Alguersuari,Sébastien Buemi,21,35,,,,,,1,
2011,9,British Grand Prix,Toro Rosso,Sébastien Buemi,Jaime Alguersuari,22,44,,,,,,0,
2011,9,British Grand Prix,Virgin,Jérôme d'Ambrosio,Timo Glock,25,8,17,16,0.0,0.0,0,0,1
2011,9,British Grand Prix,Virgin,Timo Glock,Jérôme d'Ambrosio,29,61,16,17,0.0,0.0,1,1,1
2011,9,British Grand Prix,Williams,Pastor Maldonado,Rubens Barrichello,26,8,14,13,0.0,0.0,0,1,1
2011,9,British Grand Prix,Williams,Rubens Barrichello,Pastor Maldonado,39,312,13,14,0.0,0.0,1,0,1
2011,10,German Grand Prix,Ferrari,Felipe Massa,Fernando Alonso,30,142,5,2,10.0,18.0,0,0,0
2011,10,German Grand Prix,Ferrari,Fernando Alonso,Felipe Massa,29,167,2,5,18.0,10.0,1,1,1
2011,10,German Grand Prix,Force India,Adrian Sutil,Paul di Resta,28,80,6,13,8.0,0.0,1,1,1
2011,10,German Grand Prix,Force India,Paul di Resta,Adrian Sutil,25,9,13,6,0.0,8.0,0,0,0
2011,10,German Grand Prix,HRT,Daniel Ricciardo,Vitantonio Liuzzi,22,1,,,,,,0,
2011,10,German Grand Prix,HRT,Vitantonio Liuzzi,Daniel Ricciardo,30,71,,,,,,1,
2011,10,German Grand Prix,Lotus,Heikki Kovalainen,Karun Chandhok,29,79,16,20,0.0,0.0,1,1,1
2011,10,German Grand Prix,Lotus,Karun Chandhok,Heikki Kovalainen,27,10,20,16,0.0,0.0,0,0,0
2011,10,German Grand Prix,McLaren,Jenson Button,Lewis Hamilton,31,198,,,,,,0,
2011,10,German Grand Prix,McLaren,Lewis Hamilton,Jenson Button,26,80,,,,,,1,
2011,10,German Grand Prix,Mercedes,Michael Schumacher,Nico Rosberg,42,277,8,7,4.0,6.0,0,0,1
2011,10,German Grand Prix,Mercedes,Nico Rosberg,Michael Schumacher,26,98,7,8,6.0,4.0,1,1,1
2011,10,German Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,34,166,3,4,15.0,12.0,1,1,1
2011,10,German Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,24,71,4,3,12.0,15.0,0,0,1
2011,10,German Grand Prix,Renault,Nick Heidfeld,Vitaly Petrov,34,181,,,,,,0,
2011,10,German Grand Prix,Renault,Vitaly Petrov,Nick Heidfeld,26,28,,,,,,1,
2011,10,German Grand Prix,Sauber,Kamui Kobayashi,Sergio Pérez,24,30,9,11,2.0,0.0,1,0,1
2011,10,German Grand Prix,Sauber,Sergio Pérez,Kamui Kobayashi,21,7,11,9,0.0,2.0,0,1,0
2011,10,German Grand Prix,Toro Rosso,Jaime Alguersuari,Sébastien Buemi,21,36,12,15,0.0,0.0,1,0,1
2011,10,German Grand Prix,Toro Rosso,Sébastien Buemi,Jaime Alguersuari,22,45,15,12,0.0,0.0,0,1,0
2011,10,German Grand Prix,Virgin,Jérôme d'Ambrosio,Timo Glock,25,9,18,17,0.0,0.0,0,0,1
2011,10,German Grand Prix,Virgin,Timo Glock,Jérôme d'Ambrosio,29,62,17,18,0.0,0.0,1,1,1
2011,10,German Grand Prix,Williams,Pastor Maldonado,Rubens Barrichello,26,9,,,,,,1,
2011,10,German Grand Prix,Williams,Rubens Barrichello,Pastor Maldonado,39,313,,,,,,0,
2011,11,Hungarian Grand Prix,Ferrari,Felipe Massa,Fernando Alonso,30,143,6,3,8.0,15.0,0,1,0
2011,11,Hungarian Grand Prix,Ferrari,Fernando Alonso,Felipe Massa,30,168,3,6,15.0,8.0,1,0,1
2011,11,Hungarian Grand Prix,Force India,Adrian Sutil,Paul di Resta,28,81,14,7,0.0,6.0,0,1,0
2011,11,Hungarian Grand Prix,Force India,Paul di Resta,Adrian Sutil,25,10,7,14,6.0,0.0,1,0,1
2011,11,Hungarian Grand Prix,HRT,Daniel Ricciardo,Vitantonio Liuzzi,22,2,18,20,0.0,0.0,1,0,1
2011,11,Hungarian Grand Prix,HRT,Vitantonio Liuzzi,Daniel Ricciardo,30,72,20,18,0.0,0.0,0,1,0
2011,11,Hungarian Grand Prix,Lotus,Heikki Kovalainen,Jarno Trulli,29,80,,,,,,1,
2011,11,Hungarian Grand Prix,Lotus,Jarno Trulli,Heikki Kovalainen,37,243,,,,,,0,
2011,11,Hungarian Grand Prix,McLaren,Jenson Button,Lewis Hamilton,31,199,1,4,25.0,12.0,1,0,1
2011,11,Hungarian Grand Prix,McLaren,Lewis Hamilton,Jenson Button,26,81,4,1,12.0,25.0,0,1,0
2011,11,Hungarian Grand Prix,Mercedes,Michael Schumacher,Nico Rosberg,42,278,,,,,,0,
2011,11,Hungarian Grand Prix,Mercedes,Nico Rosberg,Michael Schumacher,26,99,,,,,,1,
2011,11,Hungarian Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,34,167,5,2,10.0,18.0,0,0,0
2011,11,Hungarian Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,24,72,2,5,18.0,10.0,1,1,1
2011,11,Hungarian Grand Prix,Renault,Nick Heidfeld,Vitaly Petrov,34,182,,,,,,0,
2011,11,Hungarian Grand Prix,Renault,Vitaly Petrov,Nick Heidfeld,26,29,,,,,,1,
2011,11,Hungarian Grand Prix,Sauber,Kamui Kobayashi,Sergio Pérez,24,31,11,15,0.0,0.0,1,0,1
2011,11,Hungarian Grand Prix,Sauber,Sergio Pérez,Kamui Kobayashi,21,8,15,11,0.0,0.0,0,1,0
2011,11,Hungarian Grand Prix,Toro Rosso,Jaime Alguersuari,Sébastien Buemi,21,37,10,8,1.0,4.0,0,1,0
2011,11,Hungarian Grand Prix,Toro Rosso,Sébastien Buemi,Jaime Alguersuari,22,46,8,10,4.0,1.0,1,0,1
2011,11,Hungarian Grand Prix,Virgin,Jérôme d'Ambrosio,Timo Glock,25,10,19,17,0.0,0.0,0,0,0
2011,11,Hungarian Grand Prix,Virgin,Timo Glock,Jérôme d'Ambrosio,29,63,17,19,0.0,0.0,1,1,1
2011,11,Hungarian Grand Prix,Williams,Pastor Maldonado,Rubens Barrichello,26,10,16,13,0.0,0.0,0,0,0
2011,11,Hungarian Grand Prix,Williams,Rubens Barrichello,Pastor Maldonado,39,314,13,16,0.0,0.0,1,1,1
2011,12,Belgian Grand Prix,Ferrari,Felipe Massa,Fernando Alonso,30,144,8,4,4.0,12.0,0,1,0
2011,12,Belgian Grand Prix,Ferrari,Fernando Alonso,Felipe Massa,30,169,4,8,12.0,4.0,1,0,1
2011,12,Belgian Grand Prix,Force India,Adrian Sutil,Paul di Resta,28,82,7,11,6.0,0.0,1,1,1
2011,12,Belgian Grand Prix,Force India,Paul di Resta,Adrian Sutil,25,11,11,7,0.0,6.0,0,0,0
2011,12,Belgian Grand Prix,HRT,Daniel Ricciardo,Vitantonio Liuzzi,22,3,,,,,,0,
2011,12,Belgian Grand Prix,HRT,Vitantonio Liuzzi,Daniel Ricciardo,31,73,,,,,,1,
2011,12,Belgian Grand Prix,Lotus,Heikki Kovalainen,Jarno Trulli,29,81,15,14,0.0,0.0,0,1,1
2011,12,Belgian Grand Prix,Lotus,Jarno Trulli,Heikki Kovalainen,37,244,14,15,0.0,0.0,1,0,1
2011,12,Belgian Grand Prix,McLaren,Jenson Button,Lewis Hamilton,31,200,,,,,,0,
2011,12,Belgian Grand Prix,McLaren,Lewis Hamilton,Jenson Button,26,82,,,,,,1,
2011,12,Belgian Grand Prix,Mercedes,Michael Schumacher,Nico Rosberg,42,279,5,6,10.0,8.0,1,,1
2011,12,Belgian Grand Prix,Mercedes,Nico Rosberg,Michael Schumacher,26,100,6,5,8.0,10.0,0,,1
2011,12,Belgian Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,35,168,2,1,18.0,25.0,0,0,1
2011,12,Belgian Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,24,73,1,2,25.0,18.0,1,1,1
2011,12,Belgian Grand Prix,Renault,Bruno Senna,Vitaly Petrov,27,18,13,9,0.0,2.0,0,1,0
2011,12,Belgian Grand Prix,Renault,Vitaly Petrov,Bruno Senna,26,30,9,13,2.0,0.0,1,0,1
2011,12,Belgian Grand Prix,Sauber,Kamui Kobayashi,Sergio Pérez,24,32,,,,,,0,
2011,12,Belgian Grand Prix,Sauber,Sergio Pérez,Kamui Kobayashi,21,9,,,,,,1,
2011,12,Belgian Grand Prix,Toro Rosso,Jaime Alguersuari,Sébastien Buemi,21,38,,,,,,1,
2011,12,Belgian Grand Prix,Toro Rosso,Sébastien Buemi,Jaime Alguersuari,22,47,,,,,,0,
2011,12,Belgian Grand Prix,Virgin,Jérôme d'Ambrosio,Timo Glock,25,11,17,18,0.0,0.0,1,0,1
2011,12,Belgian Grand Prix,Virgin,Timo Glock,Jérôme d'Ambrosio,29,64,18,17,0.0,0.0,0,1,1
2011,12,Belgian Grand Prix,Williams,Pastor Maldonado,Rubens Barrichello,26,11,10,16,1.0,0.0,1,0,1
2011,12,Belgian Grand Prix,Williams,Rubens Barrichello,Pastor Maldonado,39,315,16,10,0.0,1.0,0,1,0
2011,13,Italian Grand Prix,Ferrari,Felipe Massa,Fernando Alonso,30,145,6,3,8.0,15.0,0,0,0
2011,13,Italian Grand Prix,Ferrari,Fernando Alonso,Felipe Massa,30,170,3,6,15.0,8.0,1,1,1
2011,13,Italian Grand Prix,Force India,Adrian Sutil,Paul di Resta,28,83,,,,,,0,
2011,13,Italian Grand Prix,Force India,Paul di Resta,Adrian Sutil,25,12,,,,,,1,
2011,13,Italian Grand Prix,HRT,Daniel Ricciardo,Vitantonio Liuzzi,22,4,,,,,,1,
2011,13,Italian Grand Prix,HRT,Vitantonio Liuzzi,Daniel Ricciardo,31,74,,,,,,0,
2011,13,Italian Grand Prix,Lotus,Heikki Kovalainen,Jarno Trulli,29,82,13,14,0.0,0.0,1,0,1
2011,13,Italian Grand Prix,Lotus,Jarno Trulli,Heikki Kovalainen,37,245,14,13,0.0,0.0,0,1,1
2011,13,Italian Grand Prix,McLaren,Jenson Button,Lewis Hamilton,31,201,2,4,18.0,12.0,1,0,1
2011,13,Italian Grand Prix,McLaren,Lewis Hamilton,Jenson Button,26,83,4,2,12.0,18.0,0,1,0
2011,13,Italian Grand Prix,Mercedes,Michael Schumacher,Nico Rosberg,42,280,,,,,,1,
2011,13,Italian Grand Prix,Mercedes,Nico Rosberg,Michael Schumacher,26,101,,,,,,0,
2011,13,Italian Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,35,169,,,,,,0,
2011,13,Italian Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,24,74,,,,,,1,
2011,13,Italian Grand Prix,Renault,Bruno Senna,Vitaly Petrov,27,19,,,,,,0,
2011,13,Italian Grand Prix,Renault,Vitaly Petrov,Bruno Senna,27,31,,,,,,1,
2011,13,Italian Grand Prix,Sauber,Kamui Kobayashi,Sergio Pérez,24,33,,,,,,0,
2011,13,Italian Grand Prix,Sauber,Sergio Pérez,Kamui Kobayashi,21,10,,,,,,1,
2011,13,Italian Grand Prix,Toro Rosso,Jaime Alguersuari,Sébastien Buemi,21,39,7,10,6.0,1.0,1,0,1
2011,13,Italian Grand Prix,Toro Rosso,Sébastien Buemi,Jaime Alguersuari,22,48,10,7,1.0,6.0,0,1,0
2011,13,Italian Grand Prix,Virgin,Jérôme d'Ambrosio,Timo Glock,25,12,,,,,,0,
2011,13,Italian Grand Prix,Virgin,Timo Glock,Jérôme d'Ambrosio,29,65,,,,,,1,
2011,13,Italian Grand Prix,Williams,Pastor Maldonado,Rubens Barrichello,26,12,11,12,0.0,0.0,1,0,1
2011,13,Italian Grand Prix,Williams,Rubens Barrichello,Pastor Maldonado,39,316,12,11,0.0,0.0,0,1,1
2011,14,Singapore Grand Prix,Ferrari,Felipe Massa,Fernando Alonso,30,146,9,4,2.0,12.0,0,0,0
2011,14,Singapore Grand Prix,Ferrari,Fernando Alonso,Felipe Massa,30,171,4,9,12.0,2.0,1,1,1
2011,14,Singapore Grand Prix,Force India,Adrian Sutil,Paul di Resta,28,84,8,6,4.0,8.0,0,1,0
2011,14,Singapore Grand Prix,Force India,Paul di Resta,Adrian Sutil,25,13,6,8,8.0,4.0,1,0,1
2011,14,Singapore Grand Prix,HRT,Daniel Ricciardo,Vitantonio Liuzzi,22,5,19,20,0.0,0.0,1,1,1
2011,14,Singapore Grand Prix,HRT,Vitantonio Liuzzi,Daniel Ricciardo,31,75,20,19,0.0,0.0,0,0,1
2011,14,Singapore Grand Prix,Lotus,Heikki Kovalainen,Jarno Trulli,29,83,,,,,,1,
2011,14,Singapore Grand Prix,Lotus,Jarno Trulli,Heikki Kovalainen,37,246,,,,,,0,
2011,14,Singapore Grand Prix,McLaren,Jenson Button,Lewis Hamilton,31,202,2,5,18.0,10.0,1,1,1
2011,14,Singapore Grand Prix,McLaren,Lewis Hamilton,Jenson Button,26,84,5,2,10.0,18.0,0,0,0
2011,14,Singapore Grand Prix,Mercedes,Michael Schumacher,Nico Rosberg,42,281,,,,,,0,
2011,14,Singapore Grand Prix,Mercedes,Nico Rosberg,Michael Schumacher,26,102,,,,,,1,
2011,14,Singapore Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,35,170,3,1,15.0,25.0,0,0,0
2011,14,Singapore Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,24,75,1,3,25.0,15.0,1,1,1
2011,14,Singapore Grand Prix,Renault,Bruno Senna,Vitaly Petrov,27,20,15,17,0.0,0.0,1,1,1
2011,14,Singapore Grand Prix,Renault,Vitaly Petrov,Bruno Senna,27,32,17,15,0.0,0.0,0,0,0
2011,14,Singapore Grand Prix,Sauber,Kamui Kobayashi,Sergio Pérez,25,34,14,10,0.0,1.0,0,0,0
2011,14,Singapore Grand Prix,Sauber,Sergio Pérez,Kamui Kobayashi,21,11,10,14,1.0,0.0,1,1,1
2011,14,Singapore Grand Prix,Toro Rosso,Jaime Alguersuari,Sébastien Buemi,21,40,,,,,,0,
2011,14,Singapore Grand Prix,Toro Rosso,Sébastien Buemi,Jaime Alguersuari,22,49,,,,,,1,
2011,14,Singapore Grand Prix,Virgin,Jérôme d'Ambrosio,Timo Glock,25,13,,,,,,0,
2011,14,Singapore Grand Prix,Virgin,Timo Glock,Jérôme d'Ambrosio,29,66,,,,,,1,
2011,14,Singapore Grand Prix,Williams,Pastor Maldonado,Rubens Barrichello,26,13,11,13,0.0,0.0,1,0,1
2011,14,Singapore Grand Prix,Williams,Rubens Barrichello,Pastor Maldonado,39,317,13,11,0.0,0.0,0,1,0
2011,15,Japanese Grand Prix,Ferrari,Felipe Massa,Fernando Alonso,30,147,7,2,6.0,18.0,0,1,0
2011,15,Japanese Grand Prix,Ferrari,Fernando Alonso,Felipe Massa,30,172,2,7,18.0,6.0,1,0,1
2011,15,Japanese Grand Prix,Force India,Adrian Sutil,Paul di Resta,28,85,11,12,0.0,0.0,1,1,1
2011,15,Japanese Grand Prix,Force India,Paul di Resta,Adrian Sutil,25,14,12,11,0.0,0.0,0,0,1
2011,15,Japanese Grand Prix,HRT,Daniel Ricciardo,Vitantonio Liuzzi,22,6,22,23,0.0,0.0,1,,1
2011,15,Japanese Grand Prix,HRT,Vitantonio Liuzzi,Daniel Ricciardo,31,76,23,22,0.0,0.0,0,,1
2011,15,Japanese Grand Prix,Lotus,Heikki Kovalainen,Jarno Trulli,29,84,18,19,0.0,0.0,1,1,1
2011,15,Japanese Grand Prix,Lotus,Jarno Trulli,Heikki Kovalainen,37,247,19,18,0.0,0.0,0,0,1
2011,15,Japanese Grand Prix,McLaren,Jenson Button,Lewis Hamilton,31,203,1,5,25.0,10.0,1,1,1
2011,15,Japanese Grand Prix,McLaren,Lewis Hamilton,Jenson Button,26,85,5,1,10.0,25.0,0,0,0
2011,15,Japanese Grand Prix,Mercedes,Michael Schumacher,Nico Rosberg,42,282,6,10,8.0,1.0,1,,1
2011,15,Japanese Grand Prix,Mercedes,Nico Rosberg,Michael Schumacher,26,103,10,6,1.0,8.0,0,,0
2011,15,Japanese Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,35,171,4,3,12.0,15.0,0,0,1
2011,15,Japanese Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,24,76,3,4,15.0,12.0,1,1,1
2011,15,Japanese Grand Prix,Renault,Bruno Senna,Vitaly Petrov,27,21,16,9,0.0,2.0,0,1,0
2011,15,Japanese Grand Prix,Renault,Vitaly Petrov,Bruno Senna,27,33,9,16,2.0,0.0,1,0,1
2011,15,Japanese Grand Prix,Sauber,Kamui Kobayashi,Sergio Pérez,25,35,13,8,0.0,4.0,0,1,0
2011,15,Japanese Grand Prix,Sauber,Sergio Pérez,Kamui Kobayashi,21,12,8,13,4.0,0.0,1,0,1
2011,15,Japanese Grand Prix,Toro Rosso,Jaime Alguersuari,Sébastien Buemi,21,41,,,,,,0,
2011,15,Japanese Grand Prix,Toro Rosso,Sébastien Buemi,Jaime Alguersuari,22,50,,,,,,1,
2011,15,Japanese Grand Prix,Virgin,Jérôme d'Ambrosio,Timo Glock,25,14,21,20,0.0,0.0,0,1,1
2011,15,Japanese Grand Prix,Virgin,Timo Glock,Jérôme d'Ambrosio,29,67,20,21,0.0,0.0,1,0,1
2011,15,Japanese Grand Prix,Williams,Pastor Maldonado,Rubens Barrichello,26,14,14,17,0.0,0.0,1,0,1
2011,15,Japanese Grand Prix,Williams,Rubens Barrichello,Pastor Maldonado,39,318,17,14,0.0,0.0,0,1,0
2011,16,Korean Grand Prix,Ferrari,Felipe Massa,Fernando Alonso,30,148,6,5,8.0,10.0,0,1,1
2011,16,Korean Grand Prix,Ferrari,Fernando Alonso,Felipe Massa,30,173,5,6,10.0,8.0,1,0,1
2011,16,Korean Grand Prix,Force India,Adrian Sutil,Paul di Resta,28,86,11,10,0.0,1.0,0,0,1
2011,16,Korean Grand Prix,Force India,Paul di Resta,Adrian Sutil,25,15,10,11,1.0,0.0,1,1,1
2011,16,Korean Grand Prix,HRT,Daniel Ricciardo,Vitantonio Liuzzi,22,7,19,21,0.0,0.0,1,,1
2011,16,Korean Grand Prix,HRT,Vitantonio Liuzzi,Daniel Ricciardo,31,77,21,19,0.0,0.0,0,,0
2011,16,Korean Grand Prix,Lotus,Heikki Kovalainen,Jarno Trulli,29,85,14,17,0.0,0.0,1,1,1
2011,16,Korean Grand Prix,Lotus,Jarno Trulli,Heikki Kovalainen,37,248,17,14,0.0,0.0,0,0,0
2011,16,Korean Grand Prix,McLaren,Jenson Button,Lewis Hamilton,31,204,4,2,12.0,18.0,0,0,0
2011,16,Korean Grand Prix,McLaren,Lewis Hamilton,Jenson Button,26,86,2,4,18.0,12.0,1,1,1
2011,16,Korean Grand Prix,Mercedes,Michael Schumacher,Nico Rosberg,42,283,,,,,,0,
2011,16,Korean Grand Prix,Mercedes,Nico Rosberg,Michael Schumacher,26,104,,,,,,1,
2011,16,Korean Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,35,172,3,1,15.0,25.0,0,0,0
2011,16,Korean Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,24,77,1,3,25.0,15.0,1,1,1
2011,16,Korean Grand Prix,Renault,Bruno Senna,Vitaly Petrov,28,22,,,,,,0,
2011,16,Korean Grand Prix,Renault,Vitaly Petrov,Bruno Senna,27,34,,,,,,1,
2011,16,Korean Grand Prix,Sauber,Kamui Kobayashi,Sergio Pérez,25,36,15,16,0.0,0.0,1,1,1
2011,16,Korean Grand Prix,Sauber,Sergio Pérez,Kamui Kobayashi,21,13,16,15,0.0,0.0,0,0,1
2011,16,Korean Grand Prix,Toro Rosso,Jaime Alguersuari,Sébastien Buemi,21,42,7,9,6.0,2.0,1,1,1
2011,16,Korean Grand Prix,Toro Rosso,Sébastien Buemi,Jaime Alguersuari,22,51,9,7,2.0,6.0,0,0,0
2011,16,Korean Grand Prix,Virgin,Jérôme d'Ambrosio,Timo Glock,25,15,20,18,0.0,0.0,0,0,0
2011,16,Korean Grand Prix,Virgin,Timo Glock,Jérôme d'Ambrosio,29,68,18,20,0.0,0.0,1,1,1
2011,16,Korean Grand Prix,Williams,Pastor Maldonado,Rubens Barrichello,26,15,,,,,,1,
2011,16,Korean Grand Prix,Williams,Rubens Barrichello,Pastor Maldonado,39,319,,,,,,0,
2011,17,Indian Grand Prix,Ferrari,Felipe Massa,Fernando Alonso,30,149,,,,,,0,
2011,17,Indian Grand Prix,Ferrari,Fernando Alonso,Felipe Massa,30,174,,,,,,1,
2011,17,Indian Grand Prix,Force India,Adrian Sutil,Paul di Resta,28,87,9,13,2.0,0.0,1,1,1
2011,17,Indian Grand Prix,Force India,Paul di Resta,Adrian Sutil,25,16,13,9,0.0,2.0,0,0,0
2011,17,Indian Grand Prix,HRT,Daniel Ricciardo,Narain Karthikeyan,22,8,18,17,0.0,0.0,0,1,1
2011,17,Indian Grand Prix,HRT,Narain Karthikeyan,Daniel Ricciardo,34,26,17,18,0.0,0.0,1,0,1
2011,17,Indian Grand Prix,Lotus,Heikki Kovalainen,Jarno Trulli,30,86,14,19,0.0,0.0,1,1,1
2011,17,Indian Grand Prix,Lotus,Jarno Trulli,Heikki Kovalainen,37,249,19,14,0.0,0.0,0,0,0
2011,17,Indian Grand Prix,McLaren,Jenson Button,Lewis Hamilton,31,205,2,7,18.0,6.0,1,0,1
2011,17,Indian Grand Prix,McLaren,Lewis Hamilton,Jenson Button,26,87,7,2,6.0,18.0,0,1,0
2011,17,Indian Grand Prix,Mercedes,Michael Schumacher,Nico Rosberg,42,284,5,6,10.0,8.0,1,0,1
2011,17,Indian Grand Prix,Mercedes,Nico Rosberg,Michael Schumacher,26,105,6,5,8.0,10.0,0,1,1
2011,17,Indian Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,35,173,4,1,12.0,25.0,0,0,0
2011,17,Indian Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,24,78,1,4,25.0,12.0,1,1,1
2011,17,Indian Grand Prix,Renault,Bruno Senna,Vitaly Petrov,28,23,12,11,0.0,0.0,0,0,1
2011,17,Indian Grand Prix,Renault,Vitaly Petrov,Bruno Senna,27,35,11,12,0.0,0.0,1,1,1
2011,17,Indian Grand Prix,Sauber,Kamui Kobayashi,Sergio Pérez,25,37,,,,,,0,
2011,17,Indian Grand Prix,Sauber,Sergio Pérez,Kamui Kobayashi,21,14,,,,,,1,
2011,17,Indian Grand Prix,Toro Rosso,Jaime Alguersuari,Sébastien Buemi,21,43,,,,,,0,
2011,17,Indian Grand Prix,Toro Rosso,Sébastien Buemi,Jaime Alguersuari,22,52,,,,,,1,
2011,17,Indian Grand Prix,Virgin,Jérôme d'Ambrosio,Timo Glock,25,16,,,,,,1,
2011,17,Indian Grand Prix,Virgin,Timo Glock,Jérôme d'Ambrosio,29,69,,,,,,0,
2011,17,Indian Grand Prix,Williams,Pastor Maldonado,Rubens Barrichello,26,16,,,,,,1,
2011,17,Indian Grand Prix,Williams,Rubens Barrichello,Pastor Maldonado,39,320,,,,,,0,
2011,18,Abu Dhabi Grand Prix,Ferrari,Felipe Massa,Fernando Alonso,30,150,5,2,10.0,18.0,0,0,0
2011,18,Abu Dhabi Grand Prix,Ferrari,Fernando Alonso,Felipe Massa,30,175,2,5,18.0,10.0,1,1,1
2011,18,Abu Dhabi Grand Prix,Force India,Adrian Sutil,Paul di Resta,28,88,8,9,4.0,2.0,1,1,1
2011,18,Abu Dhabi Grand Prix,Force India,Paul di Resta,Adrian Sutil,25,17,9,8,2.0,4.0,0,0,1
2011,18,Abu Dhabi Grand Prix,HRT,Daniel Ricciardo,Vitantonio Liuzzi,22,9,,,,,,1,
2011,18,Abu Dhabi Grand Prix,HRT,Vitantonio Liuzzi,Daniel Ricciardo,31,78,,,,,,0,
2011,18,Abu Dhabi Grand Prix,Lotus,Heikki Kovalainen,Jarno Trulli,30,87,17,18,0.0,0.0,1,1,1
2011,18,Abu Dhabi Grand Prix,Lotus,Jarno Trulli,Heikki Kovalainen,37,250,18,17,0.0,0.0,0,0,1
2011,18,Abu Dhabi Grand Prix,McLaren,Jenson Button,Lewis Hamilton,31,206,3,1,15.0,25.0,0,0,0
2011,18,Abu Dhabi Grand Prix,McLaren,Lewis Hamilton,Jenson Button,26,88,1,3,25.0,15.0,1,1,1
2011,18,Abu Dhabi Grand Prix,Mercedes,Michael Schumacher,Nico Rosberg,42,285,7,6,6.0,8.0,0,0,1
2011,18,Abu Dhabi Grand Prix,Mercedes,Nico Rosberg,Michael Schumacher,26,106,6,7,8.0,6.0,1,1,1
2011,18,Abu Dhabi Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,35,174,,,,,,0,
2011,18,Abu Dhabi Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,24,79,,,,,,1,
2011,18,Abu Dhabi Grand Prix,Renault,Bruno Senna,Vitaly Petrov,28,24,16,13,0.0,0.0,0,0,0
2011,18,Abu Dhabi Grand Prix,Renault,Vitaly Petrov,Bruno Senna,27,36,13,16,0.0,0.0,1,1,1
2011,18,Abu Dhabi Grand Prix,Sauber,Kamui Kobayashi,Sergio Pérez,25,38,10,11,1.0,0.0,1,0,1
2011,18,Abu Dhabi Grand Prix,Sauber,Sergio Pérez,Kamui Kobayashi,21,15,11,10,0.0,1.0,0,1,1
2011,18,Abu Dhabi Grand Prix,Toro Rosso,Jaime Alguersuari,Sébastien Buemi,21,44,,,,,,0,
2011,18,Abu Dhabi Grand Prix,Toro Rosso,Sébastien Buemi,Jaime Alguersuari,23,53,,,,,,1,
2011,18,Abu Dhabi Grand Prix,Virgin,Jérôme d'Ambrosio,Timo Glock,25,17,,,,,,0,
2011,18,Abu Dhabi Grand Prix,Virgin,Timo Glock,Jérôme d'Ambrosio,29,70,,,,,,1,
2011,18,Abu Dhabi Grand Prix,Williams,Pastor Maldonado,Rubens Barrichello,26,17,14,12,0.0,0.0,0,,0
2011,18,Abu Dhabi Grand Prix,Williams,Rubens Barrichello,Pastor Maldonado,39,321,12,14,0.0,0.0,1,,1
2011,19,Brazilian Grand Prix,Ferrari,Felipe Massa,Fernando Alonso,30,151,5,4,10.0,12.0,0,0,1
2011,19,Brazilian Grand Prix,Ferrari,Fernando Alonso,Felipe Massa,30,176,4,5,12.0,10.0,1,1,1
2011,19,Brazilian Grand Prix,Force India,Adrian Sutil,Paul di Resta,28,89,6,8,8.0,4.0,1,1,1
2011,19,Brazilian Grand Prix,Force India,Paul di Resta,Adrian Sutil,25,18,8,6,4.0,8.0,0,0,0
2011,19,Brazilian Grand Prix,HRT,Daniel Ricciardo,Vitantonio Liuzzi,22,10,,,,,,0,
2011,19,Brazilian Grand Prix,HRT,Vitantonio Liuzzi,Daniel Ricciardo,31,79,,,,,,1,
2011,19,Brazilian Grand Prix,Lotus,Heikki Kovalainen,Jarno Trulli,30,88,16,18,0.0,0.0,1,1,1
2011,19,Brazilian Grand Prix,Lotus,Jarno Trulli,Heikki Kovalainen,37,251,18,16,0.0,0.0,0,0,0
2011,19,Brazilian Grand Prix,McLaren,Jenson Button,Lewis Hamilton,31,207,,,,,,1,
2011,19,Brazilian Grand Prix,McLaren,Lewis Hamilton,Jenson Button,26,89,,,,,,0,
2011,19,Brazilian Grand Prix,Mercedes,Michael Schumacher,Nico Rosberg,42,286,15,7,0.0,6.0,0,0,0
2011,19,Brazilian Grand Prix,Mercedes,Nico Rosberg,Michael Schumacher,26,107,7,15,6.0,0.0,1,1,1
2011,19,Brazilian Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,35,175,1,2,25.0,18.0,1,0,1
2011,19,Brazilian Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,24,80,2,1,18.0,25.0,0,1,1
2011,19,Brazilian Grand Prix,Renault,Bruno Senna,Vitaly Petrov,28,25,17,10,0.0,1.0,0,1,0
2011,19,Brazilian Grand Prix,Renault,Vitaly Petrov,Bruno Senna,27,37,10,17,1.0,0.0,1,0,1
2011,19,Brazilian Grand Prix,Sauber,Kamui Kobayashi,Sergio Pérez,25,39,9,13,2.0,0.0,1,1,1
2011,19,Brazilian Grand Prix,Sauber,Sergio Pérez,Kamui Kobayashi,21,16,13,9,0.0,2.0,0,0,0
2011,19,Brazilian Grand Prix,Toro Rosso,Jaime Alguersuari,Sébastien Buemi,21,45,11,12,0.0,0.0,1,1,1
2011,19,Brazilian Grand Prix,Toro Rosso,Sébastien Buemi,Jaime Alguersuari,23,54,12,11,0.0,0.0,0,0,1
2011,19,Brazilian Grand Prix,Virgin,Jérôme d'Ambrosio,Timo Glock,25,18,,,,,,1,
2011,19,Brazilian Grand Prix,Virgin,Timo Glock,Jérôme d'Ambrosio,29,71,,,,,,0,
2011,19,Brazilian Grand Prix,Williams,Pastor Maldonado,Rubens Barrichello,26,18,,,,,,0,
2011,19,Brazilian Grand Prix,Williams,Rubens Barrichello,Pastor Maldonado,39,322,,,,,,1,
2012,1,Australian Grand Prix,Caterham,Heikki Kovalainen,Vitaly Petrov,30,89,,,,,,1,
2012,1,Australian Grand Prix,Caterham,Vitaly Petrov,Heikki Kovalainen,27,38,,,,,,0,
2012,1,Australian Grand Prix,Ferrari,Felipe Massa,Fernando Alonso,30,152,,,,,,0,
2012,1,Australian Grand Prix,Ferrari,Fernando Alonso,Felipe Massa,30,177,,,,,,1,
2012,1,Australian Grand Prix,Force India,Nico Hülkenberg,Paul di Resta,24,19,,,,,,1,
2012,1,Australian Grand Prix,Force India,Paul di Resta,Nico Hülkenberg,25,19,,,,,,0,
2012,1,Australian Grand Prix,Lotus F1,Kimi Räikkönen,Romain Grosjean,32,156,,,,,,0,
2012,1,Australian Grand Prix,Lotus F1,Romain Grosjean,Kimi Räikkönen,25,7,,,,,,1,
2012,1,Australian Grand Prix,Marussia,Charles Pic,Timo Glock,22,0,15,14,0.0,0.0,0,0,1
2012,1,Australian Grand Prix,Marussia,Timo Glock,Charles Pic,30,72,14,15,0.0,0.0,1,1,1
2012,1,Australian Grand Prix,McLaren,Jenson Button,Lewis Hamilton,32,208,1,3,25.0,15.0,1,0,1
2012,1,Australian Grand Prix,McLaren,Lewis Hamilton,Jenson Button,27,90,3,1,15.0,25.0,0,1,0
2012,1,Australian Grand Prix,Mercedes,Michael Schumacher,Nico Rosberg,43,287,,,,,,1,
2012,1,Australian Grand Prix,Mercedes,Nico Rosberg,Michael Schumacher,26,108,,,,,,0,
2012,1,Australian Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,35,176,4,2,12.0,18.0,0,1,0
2012,1,Australian Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,24,81,2,4,18.0,12.0,1,0,1
2012,1,Australian Grand Prix,Sauber,Kamui Kobayashi,Sergio Pérez,25,40,6,8,8.0,4.0,1,1,1
2012,1,Australian Grand Prix,Sauber,Sergio Pérez,Kamui Kobayashi,22,17,8,6,4.0,8.0,0,0,0
2012,1,Australian Grand Prix,Toro Rosso,Daniel Ricciardo,Jean-Éric Vergne,22,11,9,11,2.0,0.0,1,1,1
2012,1,Australian Grand Prix,Toro Rosso,Jean-Éric Vergne,Daniel Ricciardo,21,0,11,9,0.0,2.0,0,0,0
2012,1,Australian Grand Prix,Williams,Bruno Senna,Pastor Maldonado,28,26,,,,,,0,
2012,1,Australian Grand Prix,Williams,Pastor Maldonado,Bruno Senna,27,19,,,,,,1,
2012,2,Malaysian Grand Prix,Caterham,Heikki Kovalainen,Vitaly Petrov,30,90,18,16,0.0,0.0,0,1,0
2012,2,Malaysian Grand Prix,Caterham,Vitaly Petrov,Heikki Kovalainen,27,39,16,18,0.0,0.0,1,0,1
2012,2,Malaysian Grand Prix,Ferrari,Felipe Massa,Fernando Alonso,30,153,15,1,0.0,25.0,0,0,0
2012,2,Malaysian Grand Prix,Ferrari,Fernando Alonso,Felipe Massa,30,178,1,15,25.0,0.0,1,1,1
2012,2,Malaysian Grand Prix,Force India,Nico Hülkenberg,Paul di Resta,24,20,9,7,2.0,6.0,0,0,0
2012,2,Malaysian Grand Prix,Force India,Paul di Resta,Nico Hülkenberg,25,20,7,9,6.0,2.0,1,1,1
2012,2,Malaysian Grand Prix,HRT,Narain Karthikeyan,Pedro de la Rosa,35,27,21,22,0.0,0.0,1,0,1
2012,2,Malaysian Grand Prix,HRT,Pedro de la Rosa,Narain Karthikeyan,41,84,22,21,0.0,0.0,0,1,1
2012,2,Malaysian Grand Prix,Lotus F1,Kimi Räikkönen,Romain Grosjean,32,157,,,,,,1,
2012,2,Malaysian Grand Prix,Lotus F1,Romain Grosjean,Kimi Räikkönen,25,8,,,,,,0,
2012,2,Malaysian Grand Prix,Marussia,Charles Pic,Timo Glock,22,1,20,17,0.0,0.0,0,0,0
2012,2,Malaysian Grand Prix,Marussia,Timo Glock,Charles Pic,30,73,17,20,0.0,0.0,1,1,1
2012,2,Malaysian Grand Prix,McLaren,Jenson Button,Lewis Hamilton,32,209,14,3,0.0,15.0,0,0,0
2012,2,Malaysian Grand Prix,McLaren,Lewis Hamilton,Jenson Button,27,91,3,14,15.0,0.0,1,1,1
2012,2,Malaysian Grand Prix,Mercedes,Michael Schumacher,Nico Rosberg,43,288,10,13,1.0,0.0,1,1,1
2012,2,Malaysian Grand Prix,Mercedes,Nico Rosberg,Michael Schumacher,26,109,13,10,0.0,1.0,0,0,0
2012,2,Malaysian Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,35,177,4,11,12.0,0.0,1,1,1
2012,2,Malaysian Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,24,82,11,4,0.0,12.0,0,0,0
2012,2,Malaysian Grand Prix,Sauber,Kamui Kobayashi,Sergio Pérez,25,41,,,,,,0,
2012,2,Malaysian Grand Prix,Sauber,Sergio Pérez,Kamui Kobayashi,22,18,,,,,,1,
2012,2,Malaysian Grand Prix,Toro Rosso,Daniel Ricciardo,Jean-Éric Vergne,22,12,12,8,0.0,4.0,0,1,0
2012,2,Malaysian Grand Prix,Toro Rosso,Jean-Éric Vergne,Daniel Ricciardo,21,1,8,12,4.0,0.0,1,0,1
2012,2,Malaysian Grand Prix,Williams,Bruno Senna,Pastor Maldonado,28,27,,,,,,0,
2012,2,Malaysian Grand Prix,Williams,Pastor Maldonado,Bruno Senna,27,20,,,,,,1,
2012,3,Chinese Grand Prix,Caterham,Heikki Kovalainen,Vitaly Petrov,30,91,23,18,0.0,0.0,0,1,0
2012,3,Chinese Grand Prix,Caterham,Vitaly Petrov,Heikki Kovalainen,27,40,18,23,0.0,0.0,1,0,1
2012,3,Chinese Grand Prix,Ferrari,Felipe Massa,Fernando Alonso,30,154,13,9,0.0,2.0,0,0,0
2012,3,Chinese Grand Prix,Ferrari,Fernando Alonso,Felipe Massa,30,179,9,13,2.0,0.0,1,1,1
2012,3,Chinese Grand Prix,Force India,Nico Hülkenberg,Paul di Resta,24,21,15,12,0.0,0.0,0,0,0
2012,3,Chinese Grand Prix,Force India,Paul di Resta,Nico Hülkenberg,25,21,12,15,0.0,0.0,1,1,1
2012,3,Chinese Grand Prix,HRT,Narain Karthikeyan,Pedro de la Rosa,35,28,22,21,0.0,0.0,0,0,1
2012,3,Chinese Grand Prix,HRT,Pedro de la Rosa,Narain Karthikeyan,41,85,21,22,0.0,0.0,1,1,1
2012,3,Chinese Grand Prix,Lotus F1,Kimi Räikkönen,Romain Grosjean,32,158,14,6,0.0,8.0,0,1,0
2012,3,Chinese Grand Prix,Lotus F1,Romain Grosjean,Kimi Räikkönen,25,9,6,14,8.0,0.0,1,0,1
2012,3,Chinese Grand Prix,Marussia,Charles Pic,Timo Glock,22,2,20,19,0.0,0.0,0,0,1
2012,3,Chinese Grand Prix,Marussia,Timo Glock,Charles Pic,30,74,19,20,0.0,0.0,1,1,1
2012,3,Chinese Grand Prix,McLaren,Jenson Button,Lewis Hamilton,32,210,2,3,18.0,15.0,1,0,1
2012,3,Chinese Grand Prix,McLaren,Lewis Hamilton,Jenson Button,27,92,3,2,15.0,18.0,0,1,1
2012,3,Chinese Grand Prix,Mercedes,Michael Schumacher,Nico Rosberg,43,289,,,,,,0,
2012,3,Chinese Grand Prix,Mercedes,Nico Rosberg,Michael Schumacher,26,110,,,,,,1,
2012,3,Chinese Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,35,178,4,5,12.0,10.0,1,1,1
2012,3,Chinese Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,24,83,5,4,10.0,12.0,0,0,1
2012,3,Chinese Grand Prix,Sauber,Kamui Kobayashi,Sergio Pérez,25,42,10,11,1.0,0.0,1,1,1
2012,3,Chinese Grand Prix,Sauber,Sergio Pérez,Kamui Kobayashi,22,19,11,10,0.0,1.0,0,0,1
2012,3,Chinese Grand Prix,Toro Rosso,Daniel Ricciardo,Jean-Éric Vergne,22,13,17,16,0.0,0.0,0,1,1
2012,3,Chinese Grand Prix,Toro Rosso,Jean-Éric Vergne,Daniel Ricciardo,21,2,16,17,0.0,0.0,1,0,1
2012,3,Chinese Grand Prix,Williams,Bruno Senna,Pastor Maldonado,28,28,7,8,6.0,4.0,1,0,1
2012,3,Chinese Grand Prix,Williams,Pastor Maldonado,Bruno Senna,27,21,8,7,4.0,6.0,0,1,1
2012,4,Bahrain Grand Prix,Caterham,Heikki Kovalainen,Vitaly Petrov,30,92,17,16,0.0,0.0,0,1,1
2012,4,Bahrain Grand Prix,Caterham,Vitaly Petrov,Heikki Kovalainen,27,41,16,17,0.0,0.0,1,0,1
2012,4,Bahrain Grand Prix,Ferrari,Felipe Massa,Fernando Alonso,30,155,9,7,2.0,6.0,0,0,0
2012,4,Bahrain Grand Prix,Ferrari,Fernando Alonso,Felipe Massa,30,180,7,9,6.0,2.0,1,1,1
2012,4,Bahrain Grand Prix,Force India,Nico Hülkenberg,Paul di Resta,24,22,12,6,0.0,8.0,0,0,0
2012,4,Bahrain Grand Prix,Force India,Paul di Resta,Nico Hülkenberg,26,22,6,12,8.0,0.0,1,1,1
2012,4,Bahrain Grand Prix,HRT,Narain Karthikeyan,Pedro de la Rosa,35,29,21,20,0.0,0.0,0,0,1
2012,4,Bahrain Grand Prix,HRT,Pedro de la Rosa,Narain Karthikeyan,41,86,20,21,0.0,0.0,1,1,1
2012,4,Bahrain Grand Prix,Lotus F1,Kimi Räikkönen,Romain Grosjean,32,159,2,3,18.0,15.0,1,0,1
2012,4,Bahrain Grand Prix,Lotus F1,Romain Grosjean,Kimi Räikkönen,26,10,3,2,15.0,18.0,0,1,1
2012,4,Bahrain Grand Prix,Marussia,Charles Pic,Timo Glock,22,3,,,,,,1,
2012,4,Bahrain Grand Prix,Marussia,Timo Glock,Charles Pic,30,75,,,,,,0,
2012,4,Bahrain Grand Prix,McLaren,Jenson Button,Lewis Hamilton,32,211,,,,,,0,
2012,4,Bahrain Grand Prix,McLaren,Lewis Hamilton,Jenson Button,27,93,,,,,,1,
2012,4,Bahrain Grand Prix,Mercedes,Michael Schumacher,Nico Rosberg,43,290,10,5,1.0,10.0,0,0,0
2012,4,Bahrain Grand Prix,Mercedes,Nico Rosberg,Michael Schumacher,26,111,5,10,10.0,1.0,1,1,1
2012,4,Bahrain Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,35,179,4,1,12.0,25.0,0,0,0
2012,4,Bahrain Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,24,84,1,4,25.0,12.0,1,1,1
2012,4,Bahrain Grand Prix,Sauber,Kamui Kobayashi,Sergio Pérez,25,43,13,11,0.0,0.0,0,0,0
2012,4,Bahrain Grand Prix,Sauber,Sergio Pérez,Kamui Kobayashi,22,20,11,13,0.0,0.0,1,1,1
2012,4,Bahrain Grand Prix,Toro Rosso,Daniel Ricciardo,Jean-Éric Vergne,22,14,15,14,0.0,0.0,0,1,1
2012,4,Bahrain Grand Prix,Toro Rosso,Jean-Éric Vergne,Daniel Ricciardo,21,3,14,15,0.0,0.0,1,0,1
2012,4,Bahrain Grand Prix,Williams,Bruno Senna,Pastor Maldonado,28,29,,,,,,1,
2012,4,Bahrain Grand Prix,Williams,Pastor Maldonado,Bruno Senna,27,22,,,,,,0,
2012,5,Spanish Grand Prix,Caterham,Heikki Kovalainen,Vitaly Petrov,30,93,16,17,0.0,0.0,1,0,1
2012,5,Spanish Grand Prix,Caterham,Vitaly Petrov,Heikki Kovalainen,27,42,17,16,0.0,0.0,0,1,1
2012,5,Spanish Grand Prix,Ferrari,Felipe Massa,Fernando Alonso,31,156,15,2,0.0,18.0,0,0,0
2012,5,Spanish Grand Prix,Ferrari,Fernando Alonso,Felipe Massa,30,181,2,15,18.0,0.0,1,1,1
2012,5,Spanish Grand Prix,Force India,Nico Hülkenberg,Paul di Resta,24,23,10,14,1.0,0.0,1,0,1
2012,5,Spanish Grand Prix,Force India,Paul di Resta,Nico Hülkenberg,26,23,14,10,0.0,1.0,0,1,0
2012,5,Spanish Grand Prix,HRT,Narain Karthikeyan,Pedro de la Rosa,35,30,,,,,,0,
2012,5,Spanish Grand Prix,HRT,Pedro de la Rosa,Narain Karthikeyan,41,87,,,,,,1,
2012,5,Spanish Grand Prix,Lotus F1,Kimi Räikkönen,Romain Grosjean,32,160,3,4,15.0,12.0,1,0,1
2012,5,Spanish Grand Prix,Lotus F1,Romain Grosjean,Kimi Räikkönen,26,11,4,3,12.0,15.0,0,1,1
2012,5,Spanish Grand Prix,Marussia,Charles Pic,Timo Glock,22,4,,,,,,1,
2012,5,Spanish Grand Prix,Marussia,Timo Glock,Charles Pic,30,76,,,,,,0,
2012,5,Spanish Grand Prix,McLaren,Jenson Button,Lewis Hamilton,32,212,9,8,2.0,4.0,0,0,1
2012,5,Spanish Grand Prix,McLaren,Lewis Hamilton,Jenson Button,27,94,8,9,4.0,2.0,1,1,1
2012,5,Spanish Grand Prix,Mercedes,Michael Schumacher,Nico Rosberg,43,291,,,,,,0,
2012,5,Spanish Grand Prix,Mercedes,Nico Rosberg,Michael Schumacher,26,112,,,,,,1,
2012,5,Spanish Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,35,180,11,6,0.0,8.0,0,0,0
2012,5,Spanish Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,24,85,6,11,8.0,0.0,1,1,1
2012,5,Spanish Grand Prix,Sauber,Kamui Kobayashi,Sergio Pérez,25,44,,,,,,0,
2012,5,Spanish Grand Prix,Sauber,Sergio Pérez,Kamui Kobayashi,22,21,,,,,,1,
2012,5,Spanish Grand Prix,Toro Rosso,Daniel Ricciardo,Jean-Éric Vergne,22,15,13,12,0.0,0.0,0,0,1
2012,5,Spanish Grand Prix,Toro Rosso,Jean-Éric Vergne,Daniel Ricciardo,22,4,12,13,0.0,0.0,1,1,1
2012,5,Spanish Grand Prix,Williams,Bruno Senna,Pastor Maldonado,28,30,,,,,,0,
2012,5,Spanish Grand Prix,Williams,Pastor Maldonado,Bruno Senna,27,23,,,,,,1,
2012,6,Monaco Grand Prix,Caterham,Heikki Kovalainen,Vitaly Petrov,30,94,,,,,,1,
2012,6,Monaco Grand Prix,Caterham,Vitaly Petrov,Heikki Kovalainen,27,43,,,,,,0,
2012,6,Monaco Grand Prix,Ferrari,Felipe Massa,Fernando Alonso,31,157,6,3,8.0,15.0,0,0,0
2012,6,Monaco Grand Prix,Ferrari,Fernando Alonso,Felipe Massa,30,182,3,6,15.0,8.0,1,1,1
2012,6,Monaco Grand Prix,Force India,Nico Hülkenberg,Paul di Resta,24,24,8,7,4.0,6.0,0,1,1
2012,6,Monaco Grand Prix,Force India,Paul di Resta,Nico Hülkenberg,26,24,7,8,6.0,4.0,1,0,1
2012,6,Monaco Grand Prix,HRT,Narain Karthikeyan,Pedro de la Rosa,35,31,,,,,,0,
2012,6,Monaco Grand Prix,HRT,Pedro de la Rosa,Narain Karthikeyan,41,88,,,,,,1,
2012,6,Monaco Grand Prix,Lotus F1,Kimi Räikkönen,Romain Grosjean,32,161,,,,,,0,
2012,6,Monaco Grand Prix,Lotus F1,Romain Grosjean,Kimi Räikkönen,26,12,,,,,,1,
2012,6,Monaco Grand Prix,Marussia,Charles Pic,Timo Glock,22,5,,,,,,0,
2012,6,Monaco Grand Prix,Marussia,Timo Glock,Charles Pic,30,77,,,,,,1,
2012,6,Monaco Grand Prix,McLaren,Jenson Button,Lewis Hamilton,32,213,,,,,,0,
2012,6,Monaco Grand Prix,McLaren,Lewis Hamilton,Jenson Button,27,95,,,,,,1,
2012,6,Monaco Grand Prix,Mercedes,Michael Schumacher,Nico Rosberg,43,292,,,,,,1,
2012,6,Monaco Grand Prix,Mercedes,Nico Rosberg,Michael Schumacher,26,113,,,,,,0,
2012,6,Monaco Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,35,181,1,4,25.0,12.0,1,1,1
2012,6,Monaco Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,24,86,4,1,12.0,25.0,0,0,0
2012,6,Monaco Grand Prix,Toro Rosso,Daniel Ricciardo,Jean-Éric Vergne,22,16,,,,,,1,
2012,6,Monaco Grand Prix,Toro Rosso,Jean-Éric Vergne,Daniel Ricciardo,22,5,,,,,,0,
2012,6,Monaco Grand Prix,Williams,Bruno Senna,Pastor Maldonado,28,31,,,,,,0,
2012,6,Monaco Grand Prix,Williams,Pastor Maldonado,Bruno Senna,27,24,,,,,,1,
2012,7,Canadian Grand Prix,Caterham,Heikki Kovalainen,Vitaly Petrov,30,95,18,19,0.0,0.0,1,1,1
2012,7,Canadian Grand Prix,Caterham,Vitaly Petrov,Heikki Kovalainen,27,44,19,18,0.0,0.0,0,0,1
2012,7,Canadian Grand Prix,Ferrari,Felipe Massa,Fernando Alonso,31,158,10,5,1.0,10.0,0,0,0
2012,7,Canadian Grand Prix,Ferrari,Fernando Alonso,Felipe Massa,30,183,5,10,10.0,1.0,1,1,1
2012,7,Canadian Grand Prix,Force India,Nico Hülkenberg,Paul di Resta,24,25,12,11,0.0,0.0,0,0,1
2012,7,Canadian Grand Prix,Force India,Paul di Resta,Nico Hülkenberg,26,25,11,12,0.0,0.0,1,1,1
2012,7,Canadian Grand Prix,HRT,Narain Karthikeyan,Pedro de la Rosa,35,32,,,,,,0,
2012,7,Canadian Grand Prix,HRT,Pedro de la Rosa,Narain Karthikeyan,41,89,,,,,,1,
2012,7,Canadian Grand Prix,Lotus F1,Kimi Räikkönen,Romain Grosjean,32,162,8,2,4.0,18.0,0,0,0
2012,7,Canadian Grand Prix,Lotus F1,Romain Grosjean,Kimi Räikkönen,26,13,2,8,18.0,4.0,1,1,1
2012,7,Canadian Grand Prix,Marussia,Charles Pic,Timo Glock,22,6,,,,,,0,
2012,7,Canadian Grand Prix,Marussia,Timo Glock,Charles Pic,30,78,,,,,,1,
2012,7,Canadian Grand Prix,McLaren,Jenson Button,Lewis Hamilton,32,214,16,1,0.0,25.0,0,0,0
2012,7,Canadian Grand Prix,McLaren,Lewis Hamilton,Jenson Button,27,96,1,16,25.0,0.0,1,1,1
2012,7,Canadian Grand Prix,Mercedes,Michael Schumacher,Nico Rosberg,43,293,,,,,,0,
2012,7,Canadian Grand Prix,Mercedes,Nico Rosberg,Michael Schumacher,26,114,,,,,,1,
2012,7,Canadian Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,35,182,7,4,6.0,12.0,0,0,0
2012,7,Canadian Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,24,87,4,7,12.0,6.0,1,1,1
2012,7,Canadian Grand Prix,Sauber,Kamui Kobayashi,Sergio Pérez,25,46,9,3,2.0,15.0,0,1,0
2012,7,Canadian Grand Prix,Sauber,Sergio Pérez,Kamui Kobayashi,22,23,3,9,15.0,2.0,1,0,1
2012,7,Canadian Grand Prix,Toro Rosso,Daniel Ricciardo,Jean-Éric Vergne,22,17,14,15,0.0,0.0,1,1,1
2012,7,Canadian Grand Prix,Toro Rosso,Jean-Éric Vergne,Daniel Ricciardo,22,6,15,14,0.0,0.0,0,0,1
2012,7,Canadian Grand Prix,Williams,Bruno Senna,Pastor Maldonado,28,32,17,13,0.0,0.0,0,1,0
2012,7,Canadian Grand Prix,Williams,Pastor Maldonado,Bruno Senna,27,25,13,17,0.0,0.0,1,0,1
2012,8,European Grand Prix,Caterham,Heikki Kovalainen,Vitaly Petrov,30,96,14,13,0.0,0.0,0,1,1
2012,8,European Grand Prix,Caterham,Vitaly Petrov,Heikki Kovalainen,27,45,13,14,0.0,0.0,1,0,1
2012,8,European Grand Prix,Ferrari,Felipe Massa,Fernando Alonso,31,159,16,1,0.0,25.0,0,0,0
2012,8,European Grand Prix,Ferrari,Fernando Alonso,Felipe Massa,30,184,1,16,25.0,0.0,1,1,1
2012,8,European Grand Prix,Force India,Nico Hülkenberg,Paul di Resta,24,26,5,7,10.0,6.0,1,1,1
2012,8,European Grand Prix,Force India,Paul di Resta,Nico Hülkenberg,26,26,7,5,6.0,10.0,0,0,0
2012,8,European Grand Prix,HRT,Narain Karthikeyan,Pedro de la Rosa,35,33,18,17,0.0,0.0,0,0,1
2012,8,European Grand Prix,HRT,Pedro de la Rosa,Narain Karthikeyan,41,90,17,18,0.0,0.0,1,1,1
2012,8,European Grand Prix,Lotus F1,Kimi Räikkönen,Romain Grosjean,32,163,,,,,,0,
2012,8,European Grand Prix,Lotus F1,Romain Grosjean,Kimi Räikkönen,26,14,,,,,,1,
2012,8,European Grand Prix,McLaren,Jenson Button,Lewis Hamilton,32,215,,,,,,0,
2012,8,European Grand Prix,McLaren,Lewis Hamilton,Jenson Button,27,97,,,,,,1,
2012,8,European Grand Prix,Mercedes,Michael Schumacher,Nico Rosberg,43,294,3,6,15.0,8.0,1,0,1
2012,8,European Grand Prix,Mercedes,Nico Rosberg,Michael Schumacher,26,115,6,3,8.0,15.0,0,1,0
2012,8,European Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,35,183,,,,,,0,
2012,8,European Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,24,88,,,,,,1,
2012,8,European Grand Prix,Sauber,Kamui Kobayashi,Sergio Pérez,25,47,,,,,,1,
2012,8,European Grand Prix,Sauber,Sergio Pérez,Kamui Kobayashi,22,24,,,,,,0,
2012,8,European Grand Prix,Toro Rosso,Daniel Ricciardo,Jean-Éric Vergne,22,18,,,,,,1,
2012,8,European Grand Prix,Toro Rosso,Jean-Éric Vergne,Daniel Ricciardo,22,7,,,,,,0,
2012,8,European Grand Prix,Williams,Bruno Senna,Pastor Maldonado,28,33,10,12,1.0,0.0,1,0,1
2012,8,European Grand Prix,Williams,Pastor Maldonado,Bruno Senna,27,26,12,10,0.0,1.0,0,1,0
2012,9,British Grand Prix,Caterham,Heikki Kovalainen,Vitaly Petrov,30,97,,,,,,0,
2012,9,British Grand Prix,Caterham,Vitaly Petrov,Heikki Kovalainen,27,46,,,,,,1,
2012,9,British Grand Prix,Ferrari,Felipe Massa,Fernando Alonso,31,160,4,2,12.0,18.0,0,0,0
2012,9,British Grand Prix,Ferrari,Fernando Alonso,Felipe Massa,30,185,2,4,18.0,12.0,1,1,1
2012,9,British Grand Prix,Force India,Nico Hülkenberg,Paul di Resta,24,27,,,,,,1,
2012,9,British Grand Prix,Force India,Paul di Resta,Nico Hülkenberg,26,27,,,,,,0,
2012,9,British Grand Prix,HRT,Narain Karthikeyan,Pedro de la Rosa,35,34,21,20,0.0,0.0,0,0,1
2012,9,British Grand Prix,HRT,Pedro de la Rosa,Narain Karthikeyan,41,91,20,21,0.0,0.0,1,1,1
2012,9,British Grand Prix,Lotus F1,Kimi Räikkönen,Romain Grosjean,32,164,5,6,10.0,8.0,1,1,1
2012,9,British Grand Prix,Lotus F1,Romain Grosjean,Kimi Räikkönen,26,15,6,5,8.0,10.0,0,0,1
2012,9,British Grand Prix,Marussia,Charles Pic,Timo Glock,22,8,19,18,0.0,0.0,0,0,1
2012,9,British Grand Prix,Marussia,Timo Glock,Charles Pic,30,79,18,19,0.0,0.0,1,1,1
2012,9,British Grand Prix,McLaren,Jenson Button,Lewis Hamilton,32,216,10,8,1.0,4.0,0,0,0
2012,9,British Grand Prix,McLaren,Lewis Hamilton,Jenson Button,27,98,8,10,4.0,1.0,1,1,1
2012,9,British Grand Prix,Mercedes,Michael Schumacher,Nico Rosberg,43,295,7,15,6.0,0.0,1,1,1
2012,9,British Grand Prix,Mercedes,Nico Rosberg,Michael Schumacher,27,116,15,7,0.0,6.0,0,0,0
2012,9,British Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,35,184,1,3,25.0,15.0,1,1,1
2012,9,British Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,25,89,3,1,15.0,25.0,0,0,0
2012,9,British Grand Prix,Sauber,Kamui Kobayashi,Sergio Pérez,25,48,,,,,,1,
2012,9,British Grand Prix,Sauber,Sergio Pérez,Kamui Kobayashi,22,25,,,,,,0,
2012,9,British Grand Prix,Toro Rosso,Daniel Ricciardo,Jean-Éric Vergne,23,19,13,14,0.0,0.0,1,1,1
2012,9,British Grand Prix,Toro Rosso,Jean-Éric Vergne,Daniel Ricciardo,22,8,14,13,0.0,0.0,0,0,1
2012,9,British Grand Prix,Williams,Bruno Senna,Pastor Maldonado,28,34,9,16,2.0,0.0,1,0,1
2012,9,British Grand Prix,Williams,Pastor Maldonado,Bruno Senna,27,27,16,9,0.0,2.0,0,1,0
2012,10,German Grand Prix,Caterham,Heikki Kovalainen,Vitaly Petrov,30,98,19,16,0.0,0.0,0,1,0
2012,10,German Grand Prix,Caterham,Vitaly Petrov,Heikki Kovalainen,27,46,16,19,0.0,0.0,1,0,1
2012,10,German Grand Prix,Ferrari,Felipe Massa,Fernando Alonso,31,161,12,1,0.0,25.0,0,0,0
2012,10,German Grand Prix,Ferrari,Fernando Alonso,Felipe Massa,30,186,1,12,25.0,0.0,1,1,1
2012,10,German Grand Prix,Force India,Nico Hülkenberg,Paul di Resta,24,28,9,11,2.0,0.0,1,1,1
2012,10,German Grand Prix,Force India,Paul di Resta,Nico Hülkenberg,26,28,11,9,0.0,2.0,0,0,0
2012,10,German Grand Prix,HRT,Narain Karthikeyan,Pedro de la Rosa,35,35,23,21,0.0,0.0,0,0,0
2012,10,German Grand Prix,HRT,Pedro de la Rosa,Narain Karthikeyan,41,92,21,23,0.0,0.0,1,1,1
2012,10,German Grand Prix,Lotus F1,Kimi Räikkönen,Romain Grosjean,32,165,3,18,15.0,0.0,1,1,1
2012,10,German Grand Prix,Lotus F1,Romain Grosjean,Kimi Räikkönen,26,16,18,3,0.0,15.0,0,0,0
2012,10,German Grand Prix,Marussia,Charles Pic,Timo Glock,22,9,20,22,0.0,0.0,1,1,1
2012,10,German Grand Prix,Marussia,Timo Glock,Charles Pic,30,80,22,20,0.0,0.0,0,0,0
2012,10,German Grand Prix,McLaren,Jenson Button,Lewis Hamilton,32,217,,,,,,1,
2012,10,German Grand Prix,McLaren,Lewis Hamilton,Jenson Button,27,99,,,,,,0,
2012,10,German Grand Prix,Mercedes,Michael Schumacher,Nico Rosberg,43,296,7,10,6.0,1.0,1,1,1
2012,10,German Grand Prix,Mercedes,Nico Rosberg,Michael Schumacher,27,117,10,7,1.0,6.0,0,0,0
2012,10,German Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,35,185,8,5,4.0,10.0,0,0,0
2012,10,German Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,25,90,5,8,10.0,4.0,1,1,1
2012,10,German Grand Prix,Sauber,Kamui Kobayashi,Sergio Pérez,25,49,4,6,12.0,8.0,1,0,1
2012,10,German Grand Prix,Sauber,Sergio Pérez,Kamui Kobayashi,22,26,6,4,8.0,12.0,0,1,0
2012,10,German Grand Prix,Toro Rosso,Daniel Ricciardo,Jean-Éric Vergne,23,20,13,14,0.0,0.0,1,1,1
2012,10,German Grand Prix,Toro Rosso,Jean-Éric Vergne,Daniel Ricciardo,22,9,14,13,0.0,0.0,0,0,1
2012,10,German Grand Prix,Williams,Bruno Senna,Pastor Maldonado,28,35,17,15,0.0,0.0,0,0,0
2012,10,German Grand Prix,Williams,Pastor Maldonado,Bruno Senna,27,28,15,17,0.0,0.0,1,1,1
2012,11,Hungarian Grand Prix,Caterham,Heikki Kovalainen,Vitaly Petrov,30,99,17,19,0.0,0.0,1,1,1
2012,11,Hungarian Grand Prix,Caterham,Vitaly Petrov,Heikki Kovalainen,27,47,19,17,0.0,0.0,0,0,0
2012,11,Hungarian Grand Prix,Ferrari,Felipe Massa,Fernando Alonso,31,162,9,5,2.0,10.0,0,0,0
2012,11,Hungarian Grand Prix,Ferrari,Fernando Alonso,Felipe Massa,31,187,5,9,10.0,2.0,1,1,1
2012,11,Hungarian Grand Prix,Force India,Nico Hülkenberg,Paul di Resta,24,29,11,12,0.0,0.0,1,1,1
2012,11,Hungarian Grand Prix,Force India,Paul di Resta,Nico Hülkenberg,26,29,12,11,0.0,0.0,0,0,1
2012,11,Hungarian Grand Prix,HRT,Narain Karthikeyan,Pedro de la Rosa,35,36,,,,,,0,
2012,11,Hungarian Grand Prix,HRT,Pedro de la Rosa,Narain Karthikeyan,41,93,,,,,,1,
2012,11,Hungarian Grand Prix,Lotus F1,Kimi Räikkönen,Romain Grosjean,32,166,2,3,18.0,15.0,1,0,1
2012,11,Hungarian Grand Prix,Lotus F1,Romain Grosjean,Kimi Räikkönen,26,17,3,2,15.0,18.0,0,1,1
2012,11,Hungarian Grand Prix,Marussia,Charles Pic,Timo Glock,22,10,20,21,0.0,0.0,1,1,1
2012,11,Hungarian Grand Prix,Marussia,Timo Glock,Charles Pic,30,81,21,20,0.0,0.0,0,0,1
2012,11,Hungarian Grand Prix,McLaren,Jenson Button,Lewis Hamilton,32,218,6,1,8.0,25.0,0,0,0
2012,11,Hungarian Grand Prix,McLaren,Lewis Hamilton,Jenson Button,27,100,1,6,25.0,8.0,1,1,1
2012,11,Hungarian Grand Prix,Mercedes,Michael Schumacher,Nico Rosberg,43,297,24,10,0.0,1.0,0,0,0
2012,11,Hungarian Grand Prix,Mercedes,Nico Rosberg,Michael Schumacher,27,118,10,24,1.0,0.0,1,1,1
2012,11,Hungarian Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,35,186,8,4,4.0,12.0,0,0,0
2012,11,Hungarian Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,25,91,4,8,12.0,4.0,1,1,1
2012,11,Hungarian Grand Prix,Sauber,Kamui Kobayashi,Sergio Pérez,25,50,18,14,0.0,0.0,0,0,0
2012,11,Hungarian Grand Prix,Sauber,Sergio Pérez,Kamui Kobayashi,22,27,14,18,0.0,0.0,1,1,1
2012,11,Hungarian Grand Prix,Toro Rosso,Daniel Ricciardo,Jean-Éric Vergne,23,21,15,16,0.0,0.0,1,0,1
2012,11,Hungarian Grand Prix,Toro Rosso,Jean-Éric Vergne,Daniel Ricciardo,22,10,16,15,0.0,0.0,0,1,1
2012,11,Hungarian Grand Prix,Williams,Bruno Senna,Pastor Maldonado,28,36,7,13,6.0,0.0,1,0,1
2012,11,Hungarian Grand Prix,Williams,Pastor Maldonado,Bruno Senna,27,29,13,7,0.0,6.0,0,1,0
2012,12,Belgian Grand Prix,Caterham,Heikki Kovalainen,Vitaly Petrov,30,100,17,14,0.0,0.0,0,1,0
2012,12,Belgian Grand Prix,Caterham,Vitaly Petrov,Heikki Kovalainen,27,48,14,17,0.0,0.0,1,0,1
2012,12,Belgian Grand Prix,Ferrari,Felipe Massa,Fernando Alonso,31,163,,,,,,0,
2012,12,Belgian Grand Prix,Ferrari,Fernando Alonso,Felipe Massa,31,188,,,,,,1,
2012,12,Belgian Grand Prix,Force India,Nico Hülkenberg,Paul di Resta,25,30,4,10,12.0,1.0,1,0,1
2012,12,Belgian Grand Prix,Force India,Paul di Resta,Nico Hülkenberg,26,30,10,4,1.0,12.0,0,1,0
2012,12,Belgian Grand Prix,HRT,Narain Karthikeyan,Pedro de la Rosa,35,37,,,,,,0,
2012,12,Belgian Grand Prix,HRT,Pedro de la Rosa,Narain Karthikeyan,41,94,,,,,,1,
2012,12,Belgian Grand Prix,Lotus F1,Kimi Räikkönen,Romain Grosjean,32,167,,,,,,1,
2012,12,Belgian Grand Prix,Lotus F1,Romain Grosjean,Kimi Räikkönen,26,18,,,,,,0,
2012,12,Belgian Grand Prix,Marussia,Charles Pic,Timo Glock,22,11,16,15,0.0,0.0,0,0,1
2012,12,Belgian Grand Prix,Marussia,Timo Glock,Charles Pic,30,82,15,16,0.0,0.0,1,1,1
2012,12,Belgian Grand Prix,McLaren,Jenson Button,Lewis Hamilton,32,219,,,,,,1,
2012,12,Belgian Grand Prix,McLaren,Lewis Hamilton,Jenson Button,27,101,,,,,,0,
2012,12,Belgian Grand Prix,Mercedes,Michael Schumacher,Nico Rosberg,43,298,7,11,6.0,0.0,1,1,1
2012,12,Belgian Grand Prix,Mercedes,Nico Rosberg,Michael Schumacher,27,119,11,7,0.0,6.0,0,0,0
2012,12,Belgian Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,36,187,6,2,8.0,18.0,0,1,0
2012,12,Belgian Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,25,92,2,6,18.0,8.0,1,0,1
2012,12,Belgian Grand Prix,Sauber,Kamui Kobayashi,Sergio Pérez,25,51,,,,,,1,
2012,12,Belgian Grand Prix,Sauber,Sergio Pérez,Kamui Kobayashi,22,28,,,,,,0,
2012,12,Belgian Grand Prix,Toro Rosso,Daniel Ricciardo,Jean-Éric Vergne,23,22,9,8,2.0,4.0,0,0,1
2012,12,Belgian Grand Prix,Toro Rosso,Jean-Éric Vergne,Daniel Ricciardo,22,11,8,9,4.0,2.0,1,1,1
2012,12,Belgian Grand Prix,Williams,Bruno Senna,Pastor Maldonado,28,37,,,,,,0,
2012,12,Belgian Grand Prix,Williams,Pastor Maldonado,Bruno Senna,27,30,,,,,,1,
2012,13,Italian Grand Prix,Caterham,Heikki Kovalainen,Vitaly Petrov,30,101,14,15,0.0,0.0,1,1,1
2012,13,Italian Grand Prix,Caterham,Vitaly Petrov,Heikki Kovalainen,28,49,15,14,0.0,0.0,0,0,1
2012,13,Italian Grand Prix,Ferrari,Felipe Massa,Fernando Alonso,31,164,4,3,12.0,15.0,0,1,1
2012,13,Italian Grand Prix,Ferrari,Fernando Alonso,Felipe Massa,31,189,3,4,15.0,12.0,1,0,1
2012,13,Italian Grand Prix,HRT,Narain Karthikeyan,Pedro de la Rosa,35,38,19,18,0.0,0.0,0,1,1
2012,13,Italian Grand Prix,HRT,Pedro de la Rosa,Narain Karthikeyan,41,95,18,19,0.0,0.0,1,0,1
2012,13,Italian Grand Prix,Lotus F1,Jérôme d'Ambrosio,Kimi Räikkönen,26,19,13,5,0.0,10.0,0,0,0
2012,13,Italian Grand Prix,Lotus F1,Kimi Räikkönen,Jérôme d'Ambrosio,32,168,5,13,10.0,0.0,1,1,1
2012,13,Italian Grand Prix,Marussia,Charles Pic,Timo Glock,22,12,16,17,0.0,0.0,1,0,1
2012,13,Italian Grand Prix,Marussia,Timo Glock,Charles Pic,30,83,17,16,0.0,0.0,0,1,1
2012,13,Italian Grand Prix,McLaren,Jenson Button,Lewis Hamilton,32,220,,,,,,0,
2012,13,Italian Grand Prix,McLaren,Lewis Hamilton,Jenson Button,27,102,,,,,,1,
2012,13,Italian Grand Prix,Mercedes,Michael Schumacher,Nico Rosberg,43,299,6,7,8.0,6.0,1,1,1
2012,13,Italian Grand Prix,Mercedes,Nico Rosberg,Michael Schumacher,27,120,7,6,6.0,8.0,0,0,1
2012,13,Italian Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,36,188,,,,,,0,
2012,13,Italian Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,25,93,,,,,,1,
2012,13,Italian Grand Prix,Sauber,Kamui Kobayashi,Sergio Pérez,25,52,9,2,2.0,18.0,0,1,0
2012,13,Italian Grand Prix,Sauber,Sergio Pérez,Kamui Kobayashi,22,29,2,9,18.0,2.0,1,0,1
2012,13,Italian Grand Prix,Toro Rosso,Daniel Ricciardo,Jean-Éric Vergne,23,23,,,,,,1,
2012,13,Italian Grand Prix,Toro Rosso,Jean-Éric Vergne,Daniel Ricciardo,22,12,,,,,,0,
2012,13,Italian Grand Prix,Williams,Bruno Senna,Pastor Maldonado,28,38,10,11,1.0,0.0,1,0,1
2012,13,Italian Grand Prix,Williams,Pastor Maldonado,Bruno Senna,27,31,11,10,0.0,1.0,0,1,1
2012,14,Singapore Grand Prix,Caterham,Heikki Kovalainen,Vitaly Petrov,30,102,15,19,0.0,0.0,1,0,1
2012,14,Singapore Grand Prix,Caterham,Vitaly Petrov,Heikki Kovalainen,28,50,19,15,0.0,0.0,0,1,0
2012,14,Singapore Grand Prix,Ferrari,Felipe Massa,Fernando Alonso,31,165,8,3,4.0,15.0,0,0,0
2012,14,Singapore Grand Prix,Ferrari,Fernando Alonso,Felipe Massa,31,190,3,8,15.0,4.0,1,1,1
2012,14,Singapore Grand Prix,Force India,Nico Hülkenberg,Paul di Resta,25,32,14,4,0.0,12.0,0,0,0
2012,14,Singapore Grand Prix,Force India,Paul di Resta,Nico Hülkenberg,26,32,4,14,12.0,0.0,1,1,1
2012,14,Singapore Grand Prix,HRT,Narain Karthikeyan,Pedro de la Rosa,35,39,,,,,,1,
2012,14,Singapore Grand Prix,HRT,Pedro de la Rosa,Narain Karthikeyan,41,96,,,,,,0,
2012,14,Singapore Grand Prix,Lotus F1,Kimi Räikkönen,Romain Grosjean,32,169,6,7,8.0,6.0,1,0,1
2012,14,Singapore Grand Prix,Lotus F1,Romain Grosjean,Kimi Räikkönen,26,19,7,6,6.0,8.0,0,1,1
2012,14,Singapore Grand Prix,Marussia,Charles Pic,Timo Glock,22,13,16,12,0.0,0.0,0,0,0
2012,14,Singapore Grand Prix,Marussia,Timo Glock,Charles Pic,30,84,12,16,0.0,0.0,1,1,1
2012,14,Singapore Grand Prix,McLaren,Jenson Button,Lewis Hamilton,32,221,,,,,,0,
2012,14,Singapore Grand Prix,McLaren,Lewis Hamilton,Jenson Button,27,103,,,,,,1,
2012,14,Singapore Grand Prix,Mercedes,Michael Schumacher,Nico Rosberg,43,300,,,,,,1,
2012,14,Singapore Grand Prix,Mercedes,Nico Rosberg,Michael Schumacher,27,121,,,,,,0,
2012,14,Singapore Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,36,189,11,1,0.0,25.0,0,0,0
2012,14,Singapore Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,25,94,1,11,25.0,0.0,1,1,1
2012,14,Singapore Grand Prix,Sauber,Kamui Kobayashi,Sergio Pérez,26,53,13,10,0.0,1.0,0,0,0
2012,14,Singapore Grand Prix,Sauber,Sergio Pérez,Kamui Kobayashi,22,30,10,13,1.0,0.0,1,1,1
2012,14,Singapore Grand Prix,Toro Rosso,Daniel Ricciardo,Jean-Éric Vergne,23,24,,,,,,1,
2012,14,Singapore Grand Prix,Toro Rosso,Jean-Éric Vergne,Daniel Ricciardo,22,13,,,,,,0,
2012,14,Singapore Grand Prix,Williams,Bruno Senna,Pastor Maldonado,28,39,,,,,,0,
2012,14,Singapore Grand Prix,Williams,Pastor Maldonado,Bruno Senna,27,32,,,,,,1,
2012,15,Japanese Grand Prix,Caterham,Heikki Kovalainen,Vitaly Petrov,30,103,15,17,0.0,0.0,1,1,1
2012,15,Japanese Grand Prix,Caterham,Vitaly Petrov,Heikki Kovalainen,28,51,17,15,0.0,0.0,0,0,0
2012,15,Japanese Grand Prix,Ferrari,Felipe Massa,Fernando Alonso,31,166,,,,,,0,
2012,15,Japanese Grand Prix,Ferrari,Fernando Alonso,Felipe Massa,31,191,,,,,,1,
2012,15,Japanese Grand Prix,Force India,Nico Hülkenberg,Paul di Resta,25,33,7,12,6.0,0.0,1,1,1
2012,15,Japanese Grand Prix,Force India,Paul di Resta,Nico Hülkenberg,26,33,12,7,0.0,6.0,0,0,0
2012,15,Japanese Grand Prix,HRT,Narain Karthikeyan,Pedro de la Rosa,35,40,,,,,,0,
2012,15,Japanese Grand Prix,HRT,Pedro de la Rosa,Narain Karthikeyan,41,97,,,,,,1,
2012,15,Japanese Grand Prix,Lotus F1,Kimi Räikkönen,Romain Grosjean,32,170,6,19,8.0,0.0,1,0,1
2012,15,Japanese Grand Prix,Lotus F1,Romain Grosjean,Kimi Räikkönen,26,20,19,6,0.0,8.0,0,1,0
2012,15,Japanese Grand Prix,Marussia,Charles Pic,Timo Glock,22,14,,,,,,0,
2012,15,Japanese Grand Prix,Marussia,Timo Glock,Charles Pic,30,85,,,,,,1,
2012,15,Japanese Grand Prix,McLaren,Jenson Button,Lewis Hamilton,32,222,4,5,12.0,10.0,1,1,1
2012,15,Japanese Grand Prix,McLaren,Lewis Hamilton,Jenson Button,27,104,5,4,10.0,12.0,0,0,1
2012,15,Japanese Grand Prix,Mercedes,Michael Schumacher,Nico Rosberg,43,301,,,,,,1,
2012,15,Japanese Grand Prix,Mercedes,Nico Rosberg,Michael Schumacher,27,122,,,,,,0,
2012,15,Japanese Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,36,190,9,1,2.0,25.0,0,0,0
2012,15,Japanese Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,25,95,1,9,25.0,2.0,1,1,1
2012,15,Japanese Grand Prix,Sauber,Kamui Kobayashi,Sergio Pérez,26,54,,,,,,1,
2012,15,Japanese Grand Prix,Sauber,Sergio Pérez,Kamui Kobayashi,22,31,,,,,,0,
2012,15,Japanese Grand Prix,Toro Rosso,Daniel Ricciardo,Jean-Éric Vergne,23,25,10,13,1.0,0.0,1,1,1
2012,15,Japanese Grand Prix,Toro Rosso,Jean-Éric Vergne,Daniel Ricciardo,22,14,13,10,0.0,1.0,0,0,0
2012,15,Japanese Grand Prix,Williams,Bruno Senna,Pastor Maldonado,28,40,14,8,0.0,4.0,0,0,0
2012,15,Japanese Grand Prix,Williams,Pastor Maldonado,Bruno Senna,27,33,8,14,4.0,0.0,1,1,1
2012,16,Korean Grand Prix,Caterham,Heikki Kovalainen,Vitaly Petrov,30,104,17,16,0.0,0.0,0,0,1
2012,16,Korean Grand Prix,Caterham,Vitaly Petrov,Heikki Kovalainen,28,52,16,17,0.0,0.0,1,1,1
2012,16,Korean Grand Prix,Ferrari,Felipe Massa,Fernando Alonso,31,167,4,3,12.0,15.0,0,0,1
2012,16,Korean Grand Prix,Ferrari,Fernando Alonso,Felipe Massa,31,192,3,4,15.0,12.0,1,1,1
2012,16,Korean Grand Prix,Force India,Nico Hülkenberg,Paul di Resta,25,34,6,12,8.0,0.0,1,1,1
2012,16,Korean Grand Prix,Force India,Paul di Resta,Nico Hülkenberg,26,34,12,6,0.0,8.0,0,0,0
2012,16,Korean Grand Prix,Lotus F1,Kimi Räikkönen,Romain Grosjean,32,171,5,7,10.0,6.0,1,1,1
2012,16,Korean Grand Prix,Lotus F1,Romain Grosjean,Kimi Räikkönen,26,21,7,5,6.0,10.0,0,0,0
2012,16,Korean Grand Prix,Marussia,Charles Pic,Timo Glock,22,15,19,18,0.0,0.0,0,1,1
2012,16,Korean Grand Prix,Marussia,Timo Glock,Charles Pic,30,86,18,19,0.0,0.0,1,0,1
2012,16,Korean Grand Prix,McLaren,Jenson Button,Lewis Hamilton,32,223,,,,,,0,
2012,16,Korean Grand Prix,McLaren,Lewis Hamilton,Jenson Button,27,105,,,,,,1,
2012,16,Korean Grand Prix,Mercedes,Michael Schumacher,Nico Rosberg,43,302,,,,,,0,
2012,16,Korean Grand Prix,Mercedes,Nico Rosberg,Michael Schumacher,27,123,,,,,,1,
2012,16,Korean Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,36,191,2,1,18.0,25.0,0,1,1
2012,16,Korean Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,25,96,1,2,25.0,18.0,1,0,1
2012,16,Korean Grand Prix,Sauber,Kamui Kobayashi,Sergio Pérez,26,55,,,,,,0,
2012,16,Korean Grand Prix,Sauber,Sergio Pérez,Kamui Kobayashi,22,32,,,,,,1,
2012,16,Korean Grand Prix,Toro Rosso,Daniel Ricciardo,Jean-Éric Vergne,23,26,9,8,2.0,4.0,0,1,1
2012,16,Korean Grand Prix,Toro Rosso,Jean-Éric Vergne,Daniel Ricciardo,22,15,8,9,4.0,2.0,1,0,1
2012,16,Korean Grand Prix,Williams,Bruno Senna,Pastor Maldonado,28,41,15,14,0.0,0.0,0,0,1
2012,16,Korean Grand Prix,Williams,Pastor Maldonado,Bruno Senna,27,34,14,15,0.0,0.0,1,1,1
2012,17,Indian Grand Prix,Caterham,Heikki Kovalainen,Vitaly Petrov,31,105,18,17,0.0,0.0,0,0,1
2012,17,Indian Grand Prix,Caterham,Vitaly Petrov,Heikki Kovalainen,28,53,17,18,0.0,0.0,1,1,1
2012,17,Indian Grand Prix,Ferrari,Felipe Massa,Fernando Alonso,31,168,6,2,8.0,18.0,0,0,0
2012,17,Indian Grand Prix,Ferrari,Fernando Alonso,Felipe Massa,31,193,2,6,18.0,8.0,1,1,1
2012,17,Indian Grand Prix,Force India,Nico Hülkenberg,Paul di Resta,25,35,8,12,4.0,0.0,1,1,1
2012,17,Indian Grand Prix,Force India,Paul di Resta,Nico Hülkenberg,26,35,12,8,0.0,4.0,0,0,0
2012,17,Indian Grand Prix,HRT,Narain Karthikeyan,Pedro de la Rosa,35,42,,,,,,0,
2012,17,Indian Grand Prix,HRT,Pedro de la Rosa,Narain Karthikeyan,41,99,,,,,,1,
2012,17,Indian Grand Prix,Lotus F1,Kimi Räikkönen,Romain Grosjean,33,172,7,9,6.0,2.0,1,1,1
2012,17,Indian Grand Prix,Lotus F1,Romain Grosjean,Kimi Räikkönen,26,22,9,7,2.0,6.0,0,0,0
2012,17,Indian Grand Prix,Marussia,Charles Pic,Timo Glock,22,16,19,20,0.0,0.0,1,0,1
2012,17,Indian Grand Prix,Marussia,Timo Glock,Charles Pic,30,87,20,19,0.0,0.0,0,1,1
2012,17,Indian Grand Prix,McLaren,Jenson Button,Lewis Hamilton,32,224,5,4,10.0,12.0,0,0,1
2012,17,Indian Grand Prix,McLaren,Lewis Hamilton,Jenson Button,27,106,4,5,12.0,10.0,1,1,1
2012,17,Indian Grand Prix,Mercedes,Michael Schumacher,Nico Rosberg,43,303,,,,,,0,
2012,17,Indian Grand Prix,Mercedes,Nico Rosberg,Michael Schumacher,27,124,,,,,,1,
2012,17,Indian Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,36,192,3,1,15.0,25.0,0,0,0
2012,17,Indian Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,25,97,1,3,25.0,15.0,1,1,1
2012,17,Indian Grand Prix,Sauber,Kamui Kobayashi,Sergio Pérez,26,56,,,,,,0,
2012,17,Indian Grand Prix,Sauber,Sergio Pérez,Kamui Kobayashi,22,33,,,,,,1,
2012,17,Indian Grand Prix,Toro Rosso,Daniel Ricciardo,Jean-Éric Vergne,23,27,13,15,0.0,0.0,1,1,1
2012,17,Indian Grand Prix,Toro Rosso,Jean-Éric Vergne,Daniel Ricciardo,22,16,15,13,0.0,0.0,0,0,0
2012,17,Indian Grand Prix,Williams,Bruno Senna,Pastor Maldonado,29,42,10,16,1.0,0.0,1,0,1
2012,17,Indian Grand Prix,Williams,Pastor Maldonado,Bruno Senna,27,35,16,10,0.0,1.0,0,1,0
2012,18,Abu Dhabi Grand Prix,Caterham,Heikki Kovalainen,Vitaly Petrov,31,106,13,16,0.0,0.0,1,1,1
2012,18,Abu Dhabi Grand Prix,Caterham,Vitaly Petrov,Heikki Kovalainen,28,54,16,13,0.0,0.0,0,0,0
2012,18,Abu Dhabi Grand Prix,Ferrari,Felipe Massa,Fernando Alonso,31,169,7,2,6.0,18.0,0,0,0
2012,18,Abu Dhabi Grand Prix,Ferrari,Fernando Alonso,Felipe Massa,31,194,2,7,18.0,6.0,1,1,1
2012,18,Abu Dhabi Grand Prix,Force India,Nico Hülkenberg,Paul di Resta,25,36,,,,,,1,
2012,18,Abu Dhabi Grand Prix,Force India,Paul di Resta,Nico Hülkenberg,26,36,,,,,,0,
2012,18,Abu Dhabi Grand Prix,HRT,Narain Karthikeyan,Pedro de la Rosa,35,43,,,,,,0,
2012,18,Abu Dhabi Grand Prix,HRT,Pedro de la Rosa,Narain Karthikeyan,41,100,,,,,,1,
2012,18,Abu Dhabi Grand Prix,Lotus F1,Kimi Räikkönen,Romain Grosjean,33,173,,,,,,1,
2012,18,Abu Dhabi Grand Prix,Lotus F1,Romain Grosjean,Kimi Räikkönen,26,23,,,,,,0,
2012,18,Abu Dhabi Grand Prix,Marussia,Charles Pic,Timo Glock,22,17,,,,,,1,
2012,18,Abu Dhabi Grand Prix,Marussia,Timo Glock,Charles Pic,30,88,,,,,,0,
2012,18,Abu Dhabi Grand Prix,McLaren,Jenson Button,Lewis Hamilton,32,225,,,,,,0,
2012,18,Abu Dhabi Grand Prix,McLaren,Lewis Hamilton,Jenson Button,27,107,,,,,,1,
2012,18,Abu Dhabi Grand Prix,Mercedes,Michael Schumacher,Nico Rosberg,43,304,,,,,,0,
2012,18,Abu Dhabi Grand Prix,Mercedes,Nico Rosberg,Michael Schumacher,27,125,,,,,,1,
2012,18,Abu Dhabi Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,36,193,,,,,,1,
2012,18,Abu Dhabi Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,25,98,,,,,,0,
2012,18,Abu Dhabi Grand Prix,Sauber,Kamui Kobayashi,Sergio Pérez,26,57,6,15,8.0,0.0,1,0,1
2012,18,Abu Dhabi Grand Prix,Sauber,Sergio Pérez,Kamui Kobayashi,22,34,15,6,0.0,8.0,0,1,0
2012,18,Abu Dhabi Grand Prix,Toro Rosso,Daniel Ricciardo,Jean-Éric Vergne,23,28,10,12,1.0,0.0,1,1,1
2012,18,Abu Dhabi Grand Prix,Toro Rosso,Jean-Éric Vergne,Daniel Ricciardo,22,17,12,10,0.0,1.0,0,0,0
2012,18,Abu Dhabi Grand Prix,Williams,Bruno Senna,Pastor Maldonado,29,43,8,5,4.0,10.0,0,0,0
2012,18,Abu Dhabi Grand Prix,Williams,Pastor Maldonado,Bruno Senna,27,36,5,8,10.0,4.0,1,1,1
2012,19,United States Grand Prix,Caterham,Heikki Kovalainen,Vitaly Petrov,31,107,18,17,0.0,0.0,0,0,1
2012,19,United States Grand Prix,Caterham,Vitaly Petrov,Heikki Kovalainen,28,55,17,18,0.0,0.0,1,1,1
2012,19,United States Grand Prix,Ferrari,Felipe Massa,Fernando Alonso,31,170,4,3,12.0,15.0,0,1,1
2012,19,United States Grand Prix,Ferrari,Fernando Alonso,Felipe Massa,31,195,3,4,15.0,12.0,1,0,1
2012,19,United States Grand Prix,Force India,Nico Hülkenberg,Paul di Resta,25,37,8,15,4.0,0.0,1,1,1
2012,19,United States Grand Prix,Force India,Paul di Resta,Nico Hülkenberg,26,37,15,8,0.0,4.0,0,0,0
2012,19,United States Grand Prix,HRT,Narain Karthikeyan,Pedro de la Rosa,35,44,22,21,0.0,0.0,0,0,1
2012,19,United States Grand Prix,HRT,Pedro de la Rosa,Narain Karthikeyan,41,101,21,22,0.0,0.0,1,1,1
2012,19,United States Grand Prix,Lotus F1,Kimi Räikkönen,Romain Grosjean,33,174,6,7,8.0,6.0,1,0,1
2012,19,United States Grand Prix,Lotus F1,Romain Grosjean,Kimi Räikkönen,26,24,7,6,6.0,8.0,0,1,1
2012,19,United States Grand Prix,Marussia,Charles Pic,Timo Glock,22,18,20,19,0.0,0.0,0,0,1
2012,19,United States Grand Prix,Marussia,Timo Glock,Charles Pic,30,89,19,20,0.0,0.0,1,1,1
2012,19,United States Grand Prix,McLaren,Jenson Button,Lewis Hamilton,32,226,5,1,10.0,25.0,0,0,0
2012,19,United States Grand Prix,McLaren,Lewis Hamilton,Jenson Button,27,108,1,5,25.0,10.0,1,1,1
2012,19,United States Grand Prix,Mercedes,Michael Schumacher,Nico Rosberg,43,305,16,13,0.0,0.0,0,1,0
2012,19,United States Grand Prix,Mercedes,Nico Rosberg,Michael Schumacher,27,126,13,16,0.0,0.0,1,0,1
2012,19,United States Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,36,194,,,,,,0,
2012,19,United States Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,25,99,,,,,,1,
2012,19,United States Grand Prix,Sauber,Kamui Kobayashi,Sergio Pérez,26,58,14,11,0.0,0.0,0,0,0
2012,19,United States Grand Prix,Sauber,Sergio Pérez,Kamui Kobayashi,22,35,11,14,0.0,0.0,1,1,1
2012,19,United States Grand Prix,Toro Rosso,Daniel Ricciardo,Jean-Éric Vergne,23,29,,,,,,0,
2012,19,United States Grand Prix,Toro Rosso,Jean-Éric Vergne,Daniel Ricciardo,22,18,,,,,,1,
2012,19,United States Grand Prix,Williams,Bruno Senna,Pastor Maldonado,29,44,10,9,1.0,2.0,0,0,1
2012,19,United States Grand Prix,Williams,Pastor Maldonado,Bruno Senna,27,37,9,10,2.0,1.0,1,1,1
2012,20,Brazilian Grand Prix,Caterham,Heikki Kovalainen,Vitaly Petrov,31,108,14,11,0.0,0.0,0,0,0
2012,20,Brazilian Grand Prix,Caterham,Vitaly Petrov,Heikki Kovalainen,28,56,11,14,0.0,0.0,1,1,1
2012,20,Brazilian Grand Prix,Ferrari,Felipe Massa,Fernando Alonso,31,171,3,2,15.0,18.0,0,1,1
2012,20,Brazilian Grand Prix,Ferrari,Fernando Alonso,Felipe Massa,31,196,2,3,18.0,15.0,1,0,1
2012,20,Brazilian Grand Prix,Force India,Nico Hülkenberg,Paul di Resta,25,38,,,,,,1,
2012,20,Brazilian Grand Prix,Force India,Paul di Resta,Nico Hülkenberg,26,38,,,,,,0,
2012,20,Brazilian Grand Prix,HRT,Narain Karthikeyan,Pedro de la Rosa,35,45,18,17,0.0,0.0,0,1,1
2012,20,Brazilian Grand Prix,HRT,Pedro de la Rosa,Narain Karthikeyan,41,102,17,18,0.0,0.0,1,0,1
2012,20,Brazilian Grand Prix,Lotus F1,Kimi Räikkönen,Romain Grosjean,33,175,,,,,,1,
2012,20,Brazilian Grand Prix,Lotus F1,Romain Grosjean,Kimi Räikkönen,26,25,,,,,,0,
2012,20,Brazilian Grand Prix,Marussia,Charles Pic,Timo Glock,22,19,12,16,0.0,0.0,1,0,1
2012,20,Brazilian Grand Prix,Marussia,Timo Glock,Charles Pic,30,90,16,12,0.0,0.0,0,1,0
2012,20,Brazilian Grand Prix,McLaren,Jenson Button,Lewis Hamilton,32,227,,,,,,0,
2012,20,Brazilian Grand Prix,McLaren,Lewis Hamilton,Jenson Button,27,109,,,,,,1,
2012,20,Brazilian Grand Prix,Mercedes,Michael Schumacher,Nico Rosberg,43,306,7,15,6.0,0.0,1,0,1
2012,20,Brazilian Grand Prix,Mercedes,Nico Rosberg,Michael Schumacher,27,127,15,7,0.0,6.0,0,1,0
2012,20,Brazilian Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,36,195,4,6,12.0,8.0,1,1,1
2012,20,Brazilian Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,25,100,6,4,8.0,12.0,0,0,0
2012,20,Brazilian Grand Prix,Sauber,Kamui Kobayashi,Sergio Pérez,26,59,,,,,,0,
2012,20,Brazilian Grand Prix,Sauber,Sergio Pérez,Kamui Kobayashi,22,36,,,,,,1,
2012,20,Brazilian Grand Prix,Toro Rosso,Daniel Ricciardo,Jean-Éric Vergne,23,30,13,8,0.0,4.0,0,1,0
2012,20,Brazilian Grand Prix,Toro Rosso,Jean-Éric Vergne,Daniel Ricciardo,22,19,8,13,4.0,0.0,1,0,1
2012,20,Brazilian Grand Prix,Williams,Bruno Senna,Pastor Maldonado,29,45,,,,,,0,
2012,20,Brazilian Grand Prix,Williams,Pastor Maldonado,Bruno Senna,27,38,,,,,,1,
2013,1,Australian Grand Prix,Caterham,Charles Pic,Giedo van der Garde,23,20,16,18,0.0,0.0,1,0,1
2013,1,Australian Grand Prix,Caterham,Giedo van der Garde,Charles Pic,27,0,18,16,0.0,0.0,0,1,0
2013,1,Australian Grand Prix,Ferrari,Felipe Massa,Fernando Alonso,31,172,4,2,12.0,18.0,0,1,0
2013,1,Australian Grand Prix,Ferrari,Fernando Alonso,Felipe Massa,31,197,2,4,18.0,12.0,1,0,1
2013,1,Australian Grand Prix,Force India,Adrian Sutil,Paul di Resta,30,90,7,8,6.0,4.0,1,0,1
2013,1,Australian Grand Prix,Force India,Paul di Resta,Adrian Sutil,26,39,8,7,4.0,6.0,0,1,1
2013,1,Australian Grand Prix,Lotus F1,Kimi Räikkönen,Romain Grosjean,33,176,1,10,25.0,1.0,1,1,1
2013,1,Australian Grand Prix,Lotus F1,Romain Grosjean,Kimi Räikkönen,26,26,10,1,1.0,25.0,0,0,0
2013,1,Australian Grand Prix,Marussia,Jules Bianchi,Max Chilton,23,0,15,17,0.0,0.0,1,1,1
2013,1,Australian Grand Prix,Marussia,Max Chilton,Jules Bianchi,21,0,17,15,0.0,0.0,0,0,0
2013,1,Australian Grand Prix,McLaren,Jenson Button,Sergio Pérez,33,228,9,11,2.0,0.0,1,1,1
2013,1,Australian Grand Prix,McLaren,Sergio Pérez,Jenson Button,23,37,11,9,0.0,2.0,0,0,0
2013,1,Australian Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,28,110,,,,,,1,
2013,1,Australian Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,27,128,,,,,,0,
2013,1,Australian Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,36,196,6,3,8.0,15.0,0,0,0
2013,1,Australian Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,25,101,3,6,15.0,8.0,1,1,1
2013,1,Australian Grand Prix,Sauber,Esteban Gutiérrez,Nico Hülkenberg,21,0,,,,,,0,
2013,1,Australian Grand Prix,Sauber,Nico Hülkenberg,Esteban Gutiérrez,25,39,,,,,,1,
2013,1,Australian Grand Prix,Toro Rosso,Daniel Ricciardo,Jean-Éric Vergne,23,31,,,,,,0,
2013,1,Australian Grand Prix,Toro Rosso,Jean-Éric Vergne,Daniel Ricciardo,22,20,,,,,,1,
2013,1,Australian Grand Prix,Williams,Pastor Maldonado,Valtteri Bottas,28,39,,,,,,0,
2013,1,Australian Grand Prix,Williams,Valtteri Bottas,Pastor Maldonado,23,0,,,,,,1,
2013,2,Malaysian Grand Prix,Caterham,Charles Pic,Giedo van der Garde,23,21,14,15,0.0,0.0,1,1,1
2013,2,Malaysian Grand Prix,Caterham,Giedo van der Garde,Charles Pic,27,1,15,14,0.0,0.0,0,0,1
2013,2,Malaysian Grand Prix,Ferrari,Felipe Massa,Fernando Alonso,31,173,,,,,,1,
2013,2,Malaysian Grand Prix,Ferrari,Fernando Alonso,Felipe Massa,31,198,,,,,,0,
2013,2,Malaysian Grand Prix,Force India,Adrian Sutil,Paul di Resta,30,91,,,,,,1,
2013,2,Malaysian Grand Prix,Force India,Paul di Resta,Adrian Sutil,26,40,,,,,,0,
2013,2,Malaysian Grand Prix,Lotus F1,Kimi Räikkönen,Romain Grosjean,33,177,7,6,6.0,8.0,0,1,1
2013,2,Malaysian Grand Prix,Lotus F1,Romain Grosjean,Kimi Räikkönen,26,27,6,7,8.0,6.0,1,0,1
2013,2,Malaysian Grand Prix,Marussia,Jules Bianchi,Max Chilton,23,1,13,16,0.0,0.0,1,1,1
2013,2,Malaysian Grand Prix,Marussia,Max Chilton,Jules Bianchi,21,1,16,13,0.0,0.0,0,0,0
2013,2,Malaysian Grand Prix,McLaren,Jenson Button,Sergio Pérez,33,229,,,,,,1,
2013,2,Malaysian Grand Prix,McLaren,Sergio Pérez,Jenson Button,23,38,,,,,,0,
2013,2,Malaysian Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,28,111,3,4,15.0,12.0,1,1,1
2013,2,Malaysian Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,27,129,4,3,12.0,15.0,0,0,1
2013,2,Malaysian Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,36,197,2,1,18.0,25.0,0,0,1
2013,2,Malaysian Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,25,102,1,2,25.0,18.0,1,1,1
2013,2,Malaysian Grand Prix,Sauber,Esteban Gutiérrez,Nico Hülkenberg,21,1,12,8,0.0,4.0,0,0,0
2013,2,Malaysian Grand Prix,Sauber,Nico Hülkenberg,Esteban Gutiérrez,25,39,8,12,4.0,0.0,1,1,1
2013,2,Malaysian Grand Prix,Toro Rosso,Daniel Ricciardo,Jean-Éric Vergne,23,32,,,,,,1,
2013,2,Malaysian Grand Prix,Toro Rosso,Jean-Éric Vergne,Daniel Ricciardo,22,21,,,,,,0,
2013,2,Malaysian Grand Prix,Williams,Pastor Maldonado,Valtteri Bottas,28,40,,,,,,1,
2013,2,Malaysian Grand Prix,Williams,Valtteri Bottas,Pastor Maldonado,23,1,,,,,,0,
2013,3,Chinese Grand Prix,Caterham,Charles Pic,Giedo van der Garde,23,22,16,18,0.0,0.0,1,1,1
2013,3,Chinese Grand Prix,Caterham,Giedo van der Garde,Charles Pic,27,2,18,16,0.0,0.0,0,0,0
2013,3,Chinese Grand Prix,Ferrari,Felipe Massa,Fernando Alonso,31,174,6,1,8.0,25.0,0,0,0
2013,3,Chinese Grand Prix,Ferrari,Fernando Alonso,Felipe Massa,31,199,1,6,25.0,8.0,1,1,1
2013,3,Chinese Grand Prix,Force India,Adrian Sutil,Paul di Resta,30,92,,,,,,0,
2013,3,Chinese Grand Prix,Force India,Paul di Resta,Adrian Sutil,26,41,,,,,,1,
2013,3,Chinese Grand Prix,Lotus F1,Kimi Räikkönen,Romain Grosjean,33,178,2,9,18.0,2.0,1,1,1
2013,3,Chinese Grand Prix,Lotus F1,Romain Grosjean,Kimi Räikkönen,26,28,9,2,2.0,18.0,0,0,0
2013,3,Chinese Grand Prix,Marussia,Jules Bianchi,Max Chilton,23,2,15,17,0.0,0.0,1,1,1
2013,3,Chinese Grand Prix,Marussia,Max Chilton,Jules Bianchi,21,2,17,15,0.0,0.0,0,0,0
2013,3,Chinese Grand Prix,McLaren,Jenson Button,Sergio Pérez,33,229,5,11,10.0,0.0,1,1,1
2013,3,Chinese Grand Prix,McLaren,Sergio Pérez,Jenson Button,23,39,11,5,0.0,10.0,0,0,0
2013,3,Chinese Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,28,112,,,,,,1,
2013,3,Chinese Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,27,130,,,,,,0,
2013,3,Chinese Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,36,198,,,,,,0,
2013,3,Chinese Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,25,103,,,,,,1,
2013,3,Chinese Grand Prix,Sauber,Esteban Gutiérrez,Nico Hülkenberg,21,2,,,,,,0,
2013,3,Chinese Grand Prix,Sauber,Nico Hülkenberg,Esteban Gutiérrez,25,40,,,,,,1,
2013,3,Chinese Grand Prix,Toro Rosso,Daniel Ricciardo,Jean-Éric Vergne,23,33,7,12,6.0,0.0,1,1,1
2013,3,Chinese Grand Prix,Toro Rosso,Jean-Éric Vergne,Daniel Ricciardo,22,22,12,7,0.0,6.0,0,0,0
2013,3,Chinese Grand Prix,Williams,Pastor Maldonado,Valtteri Bottas,28,41,14,13,0.0,0.0,0,1,1
2013,3,Chinese Grand Prix,Williams,Valtteri Bottas,Pastor Maldonado,23,2,13,14,0.0,0.0,1,0,1
2013,4,Bahrain Grand Prix,Caterham,Charles Pic,Giedo van der Garde,23,23,17,21,0.0,0.0,1,1,1
2013,4,Bahrain Grand Prix,Caterham,Giedo van der Garde,Charles Pic,27,3,21,17,0.0,0.0,0,0,0
2013,4,Bahrain Grand Prix,Ferrari,Felipe Massa,Fernando Alonso,31,175,15,8,0.0,4.0,0,0,0
2013,4,Bahrain Grand Prix,Ferrari,Fernando Alonso,Felipe Massa,31,200,8,15,4.0,0.0,1,1,1
2013,4,Bahrain Grand Prix,Force India,Adrian Sutil,Paul di Resta,30,93,13,4,0.0,12.0,0,0,0
2013,4,Bahrain Grand Prix,Force India,Paul di Resta,Adrian Sutil,27,42,4,13,12.0,0.0,1,1,1
2013,4,Bahrain Grand Prix,Lotus F1,Kimi Räikkönen,Romain Grosjean,33,179,2,3,18.0,15.0,1,1,1
2013,4,Bahrain Grand Prix,Lotus F1,Romain Grosjean,Kimi Räikkönen,27,29,3,2,15.0,18.0,0,0,1
2013,4,Bahrain Grand Prix,Marussia,Jules Bianchi,Max Chilton,23,3,19,20,0.0,0.0,1,1,1
2013,4,Bahrain Grand Prix,Marussia,Max Chilton,Jules Bianchi,22,3,20,19,0.0,0.0,0,0,1
2013,4,Bahrain Grand Prix,McLaren,Jenson Button,Sergio Pérez,33,230,10,6,1.0,8.0,0,1,0
2013,4,Bahrain Grand Prix,McLaren,Sergio Pérez,Jenson Button,23,40,6,10,8.0,1.0,1,0,1
2013,4,Bahrain Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,28,113,5,9,10.0,2.0,1,0,1
2013,4,Bahrain Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,27,131,9,5,2.0,10.0,0,1,0
2013,4,Bahrain Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,36,199,7,1,6.0,25.0,0,0,0
2013,4,Bahrain Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,25,104,1,7,25.0,6.0,1,1,1
2013,4,Bahrain Grand Prix,Sauber,Esteban Gutiérrez,Nico Hülkenberg,21,3,18,12,0.0,0.0,0,0,0
2013,4,Bahrain Grand Prix,Sauber,Nico Hülkenberg,Esteban Gutiérrez,25,41,12,18,0.0,0.0,1,1,1
2013,4,Bahrain Grand Prix,Toro Rosso,Daniel Ricciardo,Jean-Éric Vergne,23,34,,,,,,1,
2013,4,Bahrain Grand Prix,Toro Rosso,Jean-Éric Vergne,Daniel Ricciardo,22,23,,,,,,0,
2013,4,Bahrain Grand Prix,Williams,Pastor Maldonado,Valtteri Bottas,28,42,11,14,0.0,0.0,1,0,1
2013,4,Bahrain Grand Prix,Williams,Valtteri Bottas,Pastor Maldonado,23,3,14,11,0.0,0.0,0,1,0
2013,5,Spanish Grand Prix,Caterham,Charles Pic,Giedo van der Garde,23,24,,,,,,0,
2013,5,Spanish Grand Prix,Caterham,Giedo van der Garde,Charles Pic,28,4,,,,,,1,
2013,5,Spanish Grand Prix,Ferrari,Felipe Massa,Fernando Alonso,32,176,3,1,15.0,25.0,0,0,0
2013,5,Spanish Grand Prix,Ferrari,Fernando Alonso,Felipe Massa,31,201,1,3,25.0,15.0,1,1,1
2013,5,Spanish Grand Prix,Force India,Adrian Sutil,Paul di Resta,30,94,13,7,0.0,6.0,0,0,0
2013,5,Spanish Grand Prix,Force India,Paul di Resta,Adrian Sutil,27,43,7,13,6.0,0.0,1,1,1
2013,5,Spanish Grand Prix,Lotus F1,Kimi Räikkönen,Romain Grosjean,33,180,,,,,,1,
2013,5,Spanish Grand Prix,Lotus F1,Romain Grosjean,Kimi Räikkönen,27,30,,,,,,0,
2013,5,Spanish Grand Prix,Marussia,Jules Bianchi,Max Chilton,23,4,18,19,0.0,0.0,1,1,1
2013,5,Spanish Grand Prix,Marussia,Max Chilton,Jules Bianchi,22,4,19,18,0.0,0.0,0,0,1
2013,5,Spanish Grand Prix,McLaren,Jenson Button,Sergio Pérez,33,231,8,9,4.0,2.0,1,0,1
2013,5,Spanish Grand Prix,McLaren,Sergio Pérez,Jenson Button,23,41,9,8,2.0,4.0,0,1,1
2013,5,Spanish Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,28,114,12,6,0.0,8.0,0,0,0
2013,5,Spanish Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,27,132,6,12,8.0,0.0,1,1,1
2013,5,Spanish Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,36,200,5,4,10.0,12.0,0,0,1
2013,5,Spanish Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,25,105,4,5,12.0,10.0,1,1,1
2013,5,Spanish Grand Prix,Sauber,Esteban Gutiérrez,Nico Hülkenberg,21,4,11,15,0.0,0.0,1,0,1
2013,5,Spanish Grand Prix,Sauber,Nico Hülkenberg,Esteban Gutiérrez,25,42,15,11,0.0,0.0,0,1,0
2013,5,Spanish Grand Prix,Toro Rosso,Daniel Ricciardo,Jean-Éric Vergne,23,35,,,,,,1,
2013,5,Spanish Grand Prix,Toro Rosso,Jean-Éric Vergne,Daniel Ricciardo,23,24,,,,,,0,
2013,5,Spanish Grand Prix,Williams,Pastor Maldonado,Valtteri Bottas,28,43,14,16,0.0,0.0,1,0,1
2013,5,Spanish Grand Prix,Williams,Valtteri Bottas,Pastor Maldonado,23,4,16,14,0.0,0.0,0,1,0
2013,6,Monaco Grand Prix,Caterham,Charles Pic,Giedo van der Garde,23,25,,,,,,0,
2013,6,Monaco Grand Prix,Caterham,Giedo van der Garde,Charles Pic,28,5,,,,,,1,
2013,6,Monaco Grand Prix,Force India,Adrian Sutil,Paul di Resta,30,95,5,9,10.0,2.0,1,1,1
2013,6,Monaco Grand Prix,Force India,Paul di Resta,Adrian Sutil,27,44,9,5,2.0,10.0,0,0,0
2013,6,Monaco Grand Prix,Lotus F1,Kimi Räikkönen,Romain Grosjean,33,181,,,,,,1,
2013,6,Monaco Grand Prix,Lotus F1,Romain Grosjean,Kimi Räikkönen,27,31,,,,,,0,
2013,6,Monaco Grand Prix,McLaren,Jenson Button,Sergio Pérez,33,232,,,,,,0,
2013,6,Monaco Grand Prix,McLaren,Sergio Pérez,Jenson Button,23,42,,,,,,1,
2013,6,Monaco Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,28,115,4,1,12.0,25.0,0,0,0
2013,6,Monaco Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,27,133,1,4,25.0,12.0,1,1,1
2013,6,Monaco Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,36,201,3,2,15.0,18.0,0,0,1
2013,6,Monaco Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,25,106,2,3,18.0,15.0,1,1,1
2013,6,Monaco Grand Prix,Sauber,Esteban Gutiérrez,Nico Hülkenberg,21,5,13,11,0.0,0.0,0,0,0
2013,6,Monaco Grand Prix,Sauber,Nico Hülkenberg,Esteban Gutiérrez,25,43,11,13,0.0,0.0,1,1,1
2013,6,Monaco Grand Prix,Toro Rosso,Daniel Ricciardo,Jean-Éric Vergne,23,36,,,,,,0,
2013,6,Monaco Grand Prix,Toro Rosso,Jean-Éric Vergne,Daniel Ricciardo,23,25,,,,,,1,
2013,6,Monaco Grand Prix,Williams,Pastor Maldonado,Valtteri Bottas,28,44,,,,,,0,
2013,6,Monaco Grand Prix,Williams,Valtteri Bottas,Pastor Maldonado,23,5,,,,,,1,
2013,7,Canadian Grand Prix,Caterham,Charles Pic,Giedo van der Garde,23,26,,,,,,1,
2013,7,Canadian Grand Prix,Caterham,Giedo van der Garde,Charles Pic,28,6,,,,,,0,
2013,7,Canadian Grand Prix,Ferrari,Felipe Massa,Fernando Alonso,32,178,8,2,4.0,18.0,0,0,0
2013,7,Canadian Grand Prix,Ferrari,Fernando Alonso,Felipe Massa,31,203,2,8,18.0,4.0,1,1,1
2013,7,Canadian Grand Prix,Force India,Adrian Sutil,Paul di Resta,30,96,10,7,1.0,6.0,0,1,0
2013,7,Canadian Grand Prix,Force India,Paul di Resta,Adrian Sutil,27,45,7,10,6.0,1.0,1,0,1
2013,7,Canadian Grand Prix,Lotus F1,Kimi Räikkönen,Romain Grosjean,33,182,9,13,2.0,0.0,1,1,1
2013,7,Canadian Grand Prix,Lotus F1,Romain Grosjean,Kimi Räikkönen,27,32,13,9,0.0,2.0,0,0,0
2013,7,Canadian Grand Prix,Marussia,Jules Bianchi,Max Chilton,23,6,17,19,0.0,0.0,1,1,1
2013,7,Canadian Grand Prix,Marussia,Max Chilton,Jules Bianchi,22,6,19,17,0.0,0.0,0,0,0
2013,7,Canadian Grand Prix,McLaren,Jenson Button,Sergio Pérez,33,233,12,11,0.0,0.0,0,0,1
2013,7,Canadian Grand Prix,McLaren,Sergio Pérez,Jenson Button,23,43,11,12,0.0,0.0,1,1,1
2013,7,Canadian Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,28,116,3,5,15.0,10.0,1,1,1
2013,7,Canadian Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,27,134,5,3,10.0,15.0,0,0,0
2013,7,Canadian Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,36,202,4,1,12.0,25.0,0,0,0
2013,7,Canadian Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,25,107,1,4,25.0,12.0,1,1,1
2013,7,Canadian Grand Prix,Sauber,Esteban Gutiérrez,Nico Hülkenberg,21,6,,,,,,0,
2013,7,Canadian Grand Prix,Sauber,Nico Hülkenberg,Esteban Gutiérrez,25,44,,,,,,1,
2013,7,Canadian Grand Prix,Toro Rosso,Daniel Ricciardo,Jean-Éric Vergne,23,37,15,6,0.0,8.0,0,0,0
2013,7,Canadian Grand Prix,Toro Rosso,Jean-Éric Vergne,Daniel Ricciardo,23,26,6,15,8.0,0.0,1,1,1
2013,7,Canadian Grand Prix,Williams,Pastor Maldonado,Valtteri Bottas,28,45,16,14,0.0,0.0,0,0,0
2013,7,Canadian Grand Prix,Williams,Valtteri Bottas,Pastor Maldonado,23,6,14,16,0.0,0.0,1,1,1
2013,8,British Grand Prix,Caterham,Charles Pic,Giedo van der Garde,23,27,15,18,0.0,0.0,1,1,1
2013,8,British Grand Prix,Caterham,Giedo van der Garde,Charles Pic,28,7,18,15,0.0,0.0,0,0,0
2013,8,British Grand Prix,Ferrari,Felipe Massa,Fernando Alonso,32,179,6,3,8.0,15.0,0,0,0
2013,8,British Grand Prix,Ferrari,Fernando Alonso,Felipe Massa,31,204,3,6,15.0,8.0,1,1,1
2013,8,British Grand Prix,Force India,Adrian Sutil,Paul di Resta,30,97,7,9,6.0,2.0,1,0,1
2013,8,British Grand Prix,Force India,Paul di Resta,Adrian Sutil,27,46,9,7,2.0,6.0,0,1,0
2013,8,British Grand Prix,Lotus F1,Kimi Räikkönen,Romain Grosjean,33,183,,,,,,0,
2013,8,British Grand Prix,Lotus F1,Romain Grosjean,Kimi Räikkönen,27,33,,,,,,1,
2013,8,British Grand Prix,Marussia,Jules Bianchi,Max Chilton,23,7,16,17,0.0,0.0,1,1,1
2013,8,British Grand Prix,Marussia,Max Chilton,Jules Bianchi,22,7,17,16,0.0,0.0,0,0,1
2013,8,British Grand Prix,McLaren,Jenson Button,Sergio Pérez,33,234,,,,,,1,
2013,8,British Grand Prix,McLaren,Sergio Pérez,Jenson Button,23,44,,,,,,0,
2013,8,British Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,28,117,4,1,12.0,25.0,0,1,0
2013,8,British Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,28,135,1,4,25.0,12.0,1,0,1
2013,8,British Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,36,203,,,,,,0,
2013,8,British Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,25,108,,,,,,1,
2013,8,British Grand Prix,Sauber,Esteban Gutiérrez,Nico Hülkenberg,21,7,14,10,0.0,1.0,0,0,0
2013,8,British Grand Prix,Sauber,Nico Hülkenberg,Esteban Gutiérrez,25,45,10,14,1.0,0.0,1,1,1
2013,8,British Grand Prix,Toro Rosso,Daniel Ricciardo,Jean-Éric Vergne,23,38,,,,,,1,
2013,8,British Grand Prix,Toro Rosso,Jean-Éric Vergne,Daniel Ricciardo,23,27,,,,,,0,
2013,8,British Grand Prix,Williams,Pastor Maldonado,Valtteri Bottas,28,46,11,12,0.0,0.0,1,1,1
2013,8,British Grand Prix,Williams,Valtteri Bottas,Pastor Maldonado,23,7,12,11,0.0,0.0,0,0,1
2013,9,German Grand Prix,Caterham,Charles Pic,Giedo van der Garde,23,28,17,18,0.0,0.0,1,1,1
2013,9,German Grand Prix,Caterham,Giedo van der Garde,Charles Pic,28,8,18,17,0.0,0.0,0,0,1
2013,9,German Grand Prix,Ferrari,Felipe Massa,Fernando Alonso,32,180,,,,,,1,
2013,9,German Grand Prix,Ferrari,Fernando Alonso,Felipe Massa,31,205,,,,,,0,
2013,9,German Grand Prix,Force India,Adrian Sutil,Paul di Resta,30,98,13,11,0.0,0.0,0,0,0
2013,9,German Grand Prix,Force India,Paul di Resta,Adrian Sutil,27,47,11,13,0.0,0.0,1,1,1
2013,9,German Grand Prix,Lotus F1,Kimi Räikkönen,Romain Grosjean,33,184,2,3,18.0,15.0,1,1,1
2013,9,German Grand Prix,Lotus F1,Romain Grosjean,Kimi Räikkönen,27,34,3,2,15.0,18.0,0,0,1
2013,9,German Grand Prix,Marussia,Jules Bianchi,Max Chilton,23,8,,,,,,1,
2013,9,German Grand Prix,Marussia,Max Chilton,Jules Bianchi,22,8,,,,,,0,
2013,9,German Grand Prix,McLaren,Jenson Button,Sergio Pérez,33,235,6,8,8.0,4.0,1,1,1
2013,9,German Grand Prix,McLaren,Sergio Pérez,Jenson Button,23,45,8,6,4.0,8.0,0,0,0
2013,9,German Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,28,118,5,9,10.0,2.0,1,1,1
2013,9,German Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,28,136,9,5,2.0,10.0,0,0,0
2013,9,German Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,36,204,7,1,6.0,25.0,0,0,0
2013,9,German Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,26,109,1,7,25.0,6.0,1,1,1
2013,9,German Grand Prix,Sauber,Esteban Gutiérrez,Nico Hülkenberg,21,8,14,10,0.0,1.0,0,0,0
2013,9,German Grand Prix,Sauber,Nico Hülkenberg,Esteban Gutiérrez,25,46,10,14,1.0,0.0,1,1,1
2013,9,German Grand Prix,Toro Rosso,Daniel Ricciardo,Jean-Éric Vergne,24,39,,,,,,1,
2013,9,German Grand Prix,Toro Rosso,Jean-Éric Vergne,Daniel Ricciardo,23,28,,,,,,0,
2013,9,German Grand Prix,Williams,Pastor Maldonado,Valtteri Bottas,28,47,15,16,0.0,0.0,1,0,1
2013,9,German Grand Prix,Williams,Valtteri Bottas,Pastor Maldonado,23,8,16,15,0.0,0.0,0,1,1
2013,10,Hungarian Grand Prix,Caterham,Charles Pic,Giedo van der Garde,23,29,15,14,0.0,0.0,0,1,1
2013,10,Hungarian Grand Prix,Caterham,Giedo van der Garde,Charles Pic,28,9,14,15,0.0,0.0,1,0,1
2013,10,Hungarian Grand Prix,Ferrari,Felipe Massa,Fernando Alonso,32,181,8,5,4.0,10.0,0,0,0
2013,10,Hungarian Grand Prix,Ferrari,Fernando Alonso,Felipe Massa,31,206,5,8,10.0,4.0,1,1,1
2013,10,Hungarian Grand Prix,Force India,Adrian Sutil,Paul di Resta,30,99,,,,,,1,
2013,10,Hungarian Grand Prix,Force India,Paul di Resta,Adrian Sutil,27,48,,,,,,0,
2013,10,Hungarian Grand Prix,Lotus F1,Kimi Räikkönen,Romain Grosjean,33,185,2,6,18.0,8.0,1,0,1
2013,10,Hungarian Grand Prix,Lotus F1,Romain Grosjean,Kimi Räikkönen,27,35,6,2,8.0,18.0,0,1,0
2013,10,Hungarian Grand Prix,Marussia,Jules Bianchi,Max Chilton,23,9,16,17,0.0,0.0,1,1,1
2013,10,Hungarian Grand Prix,Marussia,Max Chilton,Jules Bianchi,22,9,17,16,0.0,0.0,0,0,1
2013,10,Hungarian Grand Prix,McLaren,Jenson Button,Sergio Pérez,33,236,7,9,6.0,2.0,1,0,1
2013,10,Hungarian Grand Prix,McLaren,Sergio Pérez,Jenson Button,23,46,9,7,2.0,6.0,0,1,0
2013,10,Hungarian Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,28,119,,,,,,1,
2013,10,Hungarian Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,28,137,,,,,,0,
2013,10,Hungarian Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,36,205,4,3,12.0,15.0,0,0,1
2013,10,Hungarian Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,26,110,3,4,15.0,12.0,1,1,1
2013,10,Hungarian Grand Prix,Sauber,Esteban Gutiérrez,Nico Hülkenberg,21,9,,,,,,0,
2013,10,Hungarian Grand Prix,Sauber,Nico Hülkenberg,Esteban Gutiérrez,25,47,,,,,,1,
2013,10,Hungarian Grand Prix,Toro Rosso,Daniel Ricciardo,Jean-Éric Vergne,24,40,13,12,0.0,0.0,0,1,1
2013,10,Hungarian Grand Prix,Toro Rosso,Jean-Éric Vergne,Daniel Ricciardo,23,29,12,13,0.0,0.0,1,0,1
2013,10,Hungarian Grand Prix,Williams,Pastor Maldonado,Valtteri Bottas,28,48,,,,,,1,
2013,10,Hungarian Grand Prix,Williams,Valtteri Bottas,Pastor Maldonado,23,9,,,,,,0,
2013,11,Belgian Grand Prix,Caterham,Charles Pic,Giedo van der Garde,23,30,,,,,,0,
2013,11,Belgian Grand Prix,Caterham,Giedo van der Garde,Charles Pic,28,10,,,,,,1,
2013,11,Belgian Grand Prix,Ferrari,Felipe Massa,Fernando Alonso,32,182,7,2,6.0,18.0,0,0,0
2013,11,Belgian Grand Prix,Ferrari,Fernando Alonso,Felipe Massa,32,207,2,7,18.0,6.0,1,1,1
2013,11,Belgian Grand Prix,Force India,Adrian Sutil,Paul di Resta,30,100,,,,,,0,
2013,11,Belgian Grand Prix,Force India,Paul di Resta,Adrian Sutil,27,49,,,,,,1,
2013,11,Belgian Grand Prix,Lotus F1,Kimi Räikkönen,Romain Grosjean,33,186,,,,,,0,
2013,11,Belgian Grand Prix,Lotus F1,Romain Grosjean,Kimi Räikkönen,27,36,,,,,,1,
2013,11,Belgian Grand Prix,Marussia,Jules Bianchi,Max Chilton,24,10,18,19,0.0,0.0,1,1,1
2013,11,Belgian Grand Prix,Marussia,Max Chilton,Jules Bianchi,22,10,19,18,0.0,0.0,0,0,1
2013,11,Belgian Grand Prix,McLaren,Jenson Button,Sergio Pérez,33,237,6,11,8.0,0.0,1,1,1
2013,11,Belgian Grand Prix,McLaren,Sergio Pérez,Jenson Button,23,47,11,6,0.0,8.0,0,0,0
2013,11,Belgian Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,28,120,3,4,15.0,12.0,1,1,1
2013,11,Belgian Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,28,138,4,3,12.0,15.0,0,0,1
2013,11,Belgian Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,36,206,5,1,10.0,25.0,0,0,0
2013,11,Belgian Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,26,111,1,5,25.0,10.0,1,1,1
2013,11,Belgian Grand Prix,Sauber,Esteban Gutiérrez,Nico Hülkenberg,22,10,14,13,0.0,0.0,0,0,1
2013,11,Belgian Grand Prix,Sauber,Nico Hülkenberg,Esteban Gutiérrez,26,48,13,14,0.0,0.0,1,1,1
2013,11,Belgian Grand Prix,Toro Rosso,Daniel Ricciardo,Jean-Éric Vergne,24,41,10,12,1.0,0.0,1,0,1
2013,11,Belgian Grand Prix,Toro Rosso,Jean-Éric Vergne,Daniel Ricciardo,23,30,12,10,0.0,1.0,0,1,0
2013,11,Belgian Grand Prix,Williams,Pastor Maldonado,Valtteri Bottas,28,49,17,15,0.0,0.0,0,1,0
2013,11,Belgian Grand Prix,Williams,Valtteri Bottas,Pastor Maldonado,23,10,15,17,0.0,0.0,1,0,1
2013,12,Italian Grand Prix,Caterham,Charles Pic,Giedo van der Garde,23,31,17,18,0.0,0.0,1,0,1
2013,12,Italian Grand Prix,Caterham,Giedo van der Garde,Charles Pic,28,11,18,17,0.0,0.0,0,1,1
2013,12,Italian Grand Prix,Ferrari,Felipe Massa,Fernando Alonso,32,183,4,2,12.0,18.0,0,1,0
2013,12,Italian Grand Prix,Ferrari,Fernando Alonso,Felipe Massa,32,208,2,4,18.0,12.0,1,0,1
2013,12,Italian Grand Prix,Force India,Adrian Sutil,Paul di Resta,30,101,,,,,,1,
2013,12,Italian Grand Prix,Force India,Paul di Resta,Adrian Sutil,27,50,,,,,,0,
2013,12,Italian Grand Prix,Lotus F1,Kimi Räikkönen,Romain Grosjean,33,187,11,8,0.0,4.0,0,1,0
2013,12,Italian Grand Prix,Lotus F1,Romain Grosjean,Kimi Räikkönen,27,37,8,11,4.0,0.0,1,0,1
2013,12,Italian Grand Prix,Marussia,Jules Bianchi,Max Chilton,24,11,19,20,0.0,0.0,1,1,1
2013,12,Italian Grand Prix,Marussia,Max Chilton,Jules Bianchi,22,11,20,19,0.0,0.0,0,0,1
2013,12,Italian Grand Prix,McLaren,Jenson Button,Sergio Pérez,33,238,10,12,1.0,0.0,1,0,1
2013,12,Italian Grand Prix,McLaren,Sergio Pérez,Jenson Button,23,48,12,10,0.0,1.0,0,1,0
2013,12,Italian Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,28,121,9,6,2.0,8.0,0,0,0
2013,12,Italian Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,28,139,6,9,8.0,2.0,1,1,1
2013,12,Italian Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,37,207,3,1,15.0,25.0,0,0,0
2013,12,Italian Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,26,112,1,3,25.0,15.0,1,1,1
2013,12,Italian Grand Prix,Sauber,Esteban Gutiérrez,Nico Hülkenberg,22,11,13,5,0.0,10.0,0,0,0
2013,12,Italian Grand Prix,Sauber,Nico Hülkenberg,Esteban Gutiérrez,26,49,5,13,10.0,0.0,1,1,1
2013,12,Italian Grand Prix,Toro Rosso,Daniel Ricciardo,Jean-Éric Vergne,24,42,,,,,,1,
2013,12,Italian Grand Prix,Toro Rosso,Jean-Éric Vergne,Daniel Ricciardo,23,31,,,,,,0,
2013,12,Italian Grand Prix,Williams,Pastor Maldonado,Valtteri Bottas,28,50,14,15,0.0,0.0,1,1,1
2013,12,Italian Grand Prix,Williams,Valtteri Bottas,Pastor Maldonado,24,11,15,14,0.0,0.0,0,0,1
2013,13,Singapore Grand Prix,Caterham,Charles Pic,Giedo van der Garde,23,32,19,16,0.0,0.0,0,1,0
2013,13,Singapore Grand Prix,Caterham,Giedo van der Garde,Charles Pic,28,12,16,19,0.0,0.0,1,0,1
2013,13,Singapore Grand Prix,Ferrari,Felipe Massa,Fernando Alonso,32,184,6,2,8.0,18.0,0,1,0
2013,13,Singapore Grand Prix,Ferrari,Fernando Alonso,Felipe Massa,32,209,2,6,18.0,8.0,1,0,1
2013,13,Singapore Grand Prix,Force India,Adrian Sutil,Paul di Resta,30,102,,,,,,1,
2013,13,Singapore Grand Prix,Force India,Paul di Resta,Adrian Sutil,27,51,,,,,,0,
2013,13,Singapore Grand Prix,Lotus F1,Kimi Räikkönen,Romain Grosjean,33,188,,,,,,0,
2013,13,Singapore Grand Prix,Lotus F1,Romain Grosjean,Kimi Räikkönen,27,38,,,,,,1,
2013,13,Singapore Grand Prix,Marussia,Jules Bianchi,Max Chilton,24,12,18,17,0.0,0.0,0,1,1
2013,13,Singapore Grand Prix,Marussia,Max Chilton,Jules Bianchi,22,12,17,18,0.0,0.0,1,0,1
2013,13,Singapore Grand Prix,McLaren,Jenson Button,Sergio Pérez,33,239,7,8,6.0,4.0,1,1,1
2013,13,Singapore Grand Prix,McLaren,Sergio Pérez,Jenson Button,23,49,8,7,4.0,6.0,0,0,1
2013,13,Singapore Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,28,122,5,4,10.0,12.0,0,0,1
2013,13,Singapore Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,28,140,4,5,12.0,10.0,1,1,1
2013,13,Singapore Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,37,208,,,,,,0,
2013,13,Singapore Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,26,113,,,,,,1,
2013,13,Singapore Grand Prix,Sauber,Esteban Gutiérrez,Nico Hülkenberg,22,12,12,9,0.0,2.0,0,1,0
2013,13,Singapore Grand Prix,Sauber,Nico Hülkenberg,Esteban Gutiérrez,26,50,9,12,2.0,0.0,1,0,1
2013,13,Singapore Grand Prix,Toro Rosso,Daniel Ricciardo,Jean-Éric Vergne,24,43,,,,,,1,
2013,13,Singapore Grand Prix,Toro Rosso,Jean-Éric Vergne,Daniel Ricciardo,23,32,,,,,,0,
2013,13,Singapore Grand Prix,Williams,Pastor Maldonado,Valtteri Bottas,28,51,11,13,0.0,0.0,1,0,1
2013,13,Singapore Grand Prix,Williams,Valtteri Bottas,Pastor Maldonado,24,12,13,11,0.0,0.0,0,1,0
2013,14,Korean Grand Prix,Caterham,Charles Pic,Giedo van der Garde,23,33,14,15,0.0,0.0,1,1,1
2013,14,Korean Grand Prix,Caterham,Giedo van der Garde,Charles Pic,28,13,15,14,0.0,0.0,0,0,1
2013,14,Korean Grand Prix,Ferrari,Felipe Massa,Fernando Alonso,32,185,9,6,2.0,8.0,0,0,0
2013,14,Korean Grand Prix,Ferrari,Fernando Alonso,Felipe Massa,32,210,6,9,8.0,2.0,1,1,1
2013,14,Korean Grand Prix,Force India,Adrian Sutil,Paul di Resta,30,103,,,,,,1,
2013,14,Korean Grand Prix,Force India,Paul di Resta,Adrian Sutil,27,52,,,,,,0,
2013,14,Korean Grand Prix,Lotus F1,Kimi Räikkönen,Romain Grosjean,33,189,2,3,18.0,15.0,1,0,1
2013,14,Korean Grand Prix,Lotus F1,Romain Grosjean,Kimi Räikkönen,27,39,3,2,15.0,18.0,0,1,1
2013,14,Korean Grand Prix,Marussia,Jules Bianchi,Max Chilton,24,13,16,17,0.0,0.0,1,1,1
2013,14,Korean Grand Prix,Marussia,Max Chilton,Jules Bianchi,22,13,17,16,0.0,0.0,0,0,1
2013,14,Korean Grand Prix,McLaren,Jenson Button,Sergio Pérez,33,240,8,10,4.0,1.0,1,0,1
2013,14,Korean Grand Prix,McLaren,Sergio Pérez,Jenson Button,23,50,10,8,1.0,4.0,0,1,0
2013,14,Korean Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,28,123,5,7,10.0,6.0,1,1,1
2013,14,Korean Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,28,141,7,5,6.0,10.0,0,0,0
2013,14,Korean Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,37,209,,,,,,0,
2013,14,Korean Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,26,114,,,,,,1,
2013,14,Korean Grand Prix,Sauber,Esteban Gutiérrez,Nico Hülkenberg,22,13,11,4,0.0,12.0,0,0,0
2013,14,Korean Grand Prix,Sauber,Nico Hülkenberg,Esteban Gutiérrez,26,51,4,11,12.0,0.0,1,1,1
2013,14,Korean Grand Prix,Toro Rosso,Daniel Ricciardo,Jean-Éric Vergne,24,44,19,18,0.0,0.0,0,1,1
2013,14,Korean Grand Prix,Toro Rosso,Jean-Éric Vergne,Daniel Ricciardo,23,33,18,19,0.0,0.0,1,0,1
2013,14,Korean Grand Prix,Williams,Pastor Maldonado,Valtteri Bottas,28,52,13,12,0.0,0.0,0,0,1
2013,14,Korean Grand Prix,Williams,Valtteri Bottas,Pastor Maldonado,24,13,12,13,0.0,0.0,1,1,1
2013,15,Japanese Grand Prix,Caterham,Charles Pic,Giedo van der Garde,23,34,,,,,,1,
2013,15,Japanese Grand Prix,Caterham,Giedo van der Garde,Charles Pic,28,14,,,,,,0,
2013,15,Japanese Grand Prix,Ferrari,Felipe Massa,Fernando Alonso,32,186,10,4,1.0,12.0,0,1,0
2013,15,Japanese Grand Prix,Ferrari,Fernando Alonso,Felipe Massa,32,211,4,10,12.0,1.0,1,0,1
2013,15,Japanese Grand Prix,Force India,Adrian Sutil,Paul di Resta,30,104,14,11,0.0,0.0,0,0,0
2013,15,Japanese Grand Prix,Force India,Paul di Resta,Adrian Sutil,27,53,11,14,0.0,0.0,1,1,1
2013,15,Japanese Grand Prix,Lotus F1,Kimi Räikkönen,Romain Grosjean,33,190,5,3,10.0,15.0,0,0,0
2013,15,Japanese Grand Prix,Lotus F1,Romain Grosjean,Kimi Räikkönen,27,40,3,5,15.0,10.0,1,1,1
2013,15,Japanese Grand Prix,Marussia,Jules Bianchi,Max Chilton,24,14,,,,,,0,
2013,15,Japanese Grand Prix,Marussia,Max Chilton,Jules Bianchi,22,14,,,,,,1,
2013,15,Japanese Grand Prix,McLaren,Jenson Button,Sergio Pérez,33,241,9,15,2.0,0.0,1,1,1
2013,15,Japanese Grand Prix,McLaren,Sergio Pérez,Jenson Button,23,51,15,9,0.0,2.0,0,0,0
2013,15,Japanese Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,28,124,,,,,,1,
2013,15,Japanese Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,28,142,,,,,,0,
2013,15,Japanese Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,37,210,2,1,18.0,25.0,0,1,1
2013,15,Japanese Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,26,115,1,2,25.0,18.0,1,0,1
2013,15,Japanese Grand Prix,Sauber,Esteban Gutiérrez,Nico Hülkenberg,22,14,7,6,6.0,8.0,0,0,1
2013,15,Japanese Grand Prix,Sauber,Nico Hülkenberg,Esteban Gutiérrez,26,52,6,7,8.0,6.0,1,1,1
2013,15,Japanese Grand Prix,Toro Rosso,Daniel Ricciardo,Jean-Éric Vergne,24,45,13,12,0.0,0.0,0,1,1
2013,15,Japanese Grand Prix,Toro Rosso,Jean-Éric Vergne,Daniel Ricciardo,23,34,12,13,0.0,0.0,1,0,1
2013,15,Japanese Grand Prix,Williams,Pastor Maldonado,Valtteri Bottas,28,53,16,17,0.0,0.0,1,0,1
2013,15,Japanese Grand Prix,Williams,Valtteri Bottas,Pastor Maldonado,24,14,17,16,0.0,0.0,0,1,1
2013,16,Indian Grand Prix,Caterham,Charles Pic,Giedo van der Garde,23,35,,,,,,0,
2013,16,Indian Grand Prix,Caterham,Giedo van der Garde,Charles Pic,28,15,,,,,,1,
2013,16,Indian Grand Prix,Ferrari,Felipe Massa,Fernando Alonso,32,187,4,11,12.0,0.0,1,1,1
2013,16,Indian Grand Prix,Ferrari,Fernando Alonso,Felipe Massa,32,212,11,4,0.0,12.0,0,0,0
2013,16,Indian Grand Prix,Force India,Adrian Sutil,Paul di Resta,30,105,9,8,2.0,4.0,0,0,1
2013,16,Indian Grand Prix,Force India,Paul di Resta,Adrian Sutil,27,54,8,9,4.0,2.0,1,1,1
2013,16,Indian Grand Prix,Lotus F1,Kimi Räikkönen,Romain Grosjean,34,191,7,3,6.0,15.0,0,1,0
2013,16,Indian Grand Prix,Lotus F1,Romain Grosjean,Kimi Räikkönen,27,41,3,7,15.0,6.0,1,0,1
2013,16,Indian Grand Prix,Marussia,Jules Bianchi,Max Chilton,24,15,18,17,0.0,0.0,0,1,1
2013,16,Indian Grand Prix,Marussia,Max Chilton,Jules Bianchi,22,15,17,18,0.0,0.0,1,0,1
2013,16,Indian Grand Prix,McLaren,Jenson Button,Sergio Pérez,33,242,14,5,0.0,10.0,0,0,0
2013,16,Indian Grand Prix,McLaren,Sergio Pérez,Jenson Button,23,52,5,14,10.0,0.0,1,1,1
2013,16,Indian Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,28,125,6,2,8.0,18.0,0,0,0
2013,16,Indian Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,28,143,2,6,18.0,8.0,1,1,1
2013,16,Indian Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,37,211,,,,,,0,
2013,16,Indian Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,26,116,,,,,,1,
2013,16,Indian Grand Prix,Sauber,Esteban Gutiérrez,Nico Hülkenberg,22,15,,,,,,0,
2013,16,Indian Grand Prix,Sauber,Nico Hülkenberg,Esteban Gutiérrez,26,53,,,,,,1,
2013,16,Indian Grand Prix,Toro Rosso,Daniel Ricciardo,Jean-Éric Vergne,24,46,10,13,1.0,0.0,1,1,1
2013,16,Indian Grand Prix,Toro Rosso,Jean-Éric Vergne,Daniel Ricciardo,23,35,13,10,0.0,1.0,0,0,0
2013,16,Indian Grand Prix,Williams,Pastor Maldonado,Valtteri Bottas,28,54,12,16,0.0,0.0,1,0,1
2013,16,Indian Grand Prix,Williams,Valtteri Bottas,Pastor Maldonado,24,15,16,12,0.0,0.0,0,1,0
2013,17,Abu Dhabi Grand Prix,Caterham,Charles Pic,Giedo van der Garde,23,36,19,18,0.0,0.0,0,0,1
2013,17,Abu Dhabi Grand Prix,Caterham,Giedo van der Garde,Charles Pic,28,16,18,19,0.0,0.0,1,1,1
2013,17,Abu Dhabi Grand Prix,Ferrari,Felipe Massa,Fernando Alonso,32,188,8,5,4.0,10.0,0,1,0
2013,17,Abu Dhabi Grand Prix,Ferrari,Fernando Alonso,Felipe Massa,32,213,5,8,10.0,4.0,1,0,1
2013,17,Abu Dhabi Grand Prix,Force India,Adrian Sutil,Paul di Resta,30,106,10,6,1.0,8.0,0,0,0
2013,17,Abu Dhabi Grand Prix,Force India,Paul di Resta,Adrian Sutil,27,55,6,10,8.0,1.0,1,1,1
2013,17,Abu Dhabi Grand Prix,Lotus F1,Kimi Räikkönen,Romain Grosjean,34,192,,,,,,1,
2013,17,Abu Dhabi Grand Prix,Lotus F1,Romain Grosjean,Kimi Räikkönen,27,42,,,,,,0,
2013,17,Abu Dhabi Grand Prix,Marussia,Jules Bianchi,Max Chilton,24,16,20,21,0.0,0.0,1,1,1
2013,17,Abu Dhabi Grand Prix,Marussia,Max Chilton,Jules Bianchi,22,16,21,20,0.0,0.0,0,0,1
2013,17,Abu Dhabi Grand Prix,McLaren,Jenson Button,Sergio Pérez,33,243,12,9,0.0,2.0,0,0,0
2013,17,Abu Dhabi Grand Prix,McLaren,Sergio Pérez,Jenson Button,23,53,9,12,2.0,0.0,1,1,1
2013,17,Abu Dhabi Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,28,126,7,3,6.0,15.0,0,0,0
2013,17,Abu Dhabi Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,28,144,3,7,15.0,6.0,1,1,1
2013,17,Abu Dhabi Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,37,212,2,1,18.0,25.0,0,1,1
2013,17,Abu Dhabi Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,26,117,1,2,25.0,18.0,1,0,1
2013,17,Abu Dhabi Grand Prix,Sauber,Esteban Gutiérrez,Nico Hülkenberg,22,16,13,14,0.0,0.0,1,0,1
2013,17,Abu Dhabi Grand Prix,Sauber,Nico Hülkenberg,Esteban Gutiérrez,26,54,14,13,0.0,0.0,0,1,1
2013,17,Abu Dhabi Grand Prix,Toro Rosso,Daniel Ricciardo,Jean-Éric Vergne,24,47,16,17,0.0,0.0,1,1,1
2013,17,Abu Dhabi Grand Prix,Toro Rosso,Jean-Éric Vergne,Daniel Ricciardo,23,36,17,16,0.0,0.0,0,0,1
2013,17,Abu Dhabi Grand Prix,Williams,Pastor Maldonado,Valtteri Bottas,28,55,11,15,0.0,0.0,1,1,1
2013,17,Abu Dhabi Grand Prix,Williams,Valtteri Bottas,Pastor Maldonado,24,16,15,11,0.0,0.0,0,0,0
2013,18,United States Grand Prix,Caterham,Charles Pic,Giedo van der Garde,23,37,20,19,0.0,0.0,0,0,1
2013,18,United States Grand Prix,Caterham,Giedo van der Garde,Charles Pic,28,17,19,20,0.0,0.0,1,1,1
2013,18,United States Grand Prix,Ferrari,Felipe Massa,Fernando Alonso,32,189,13,5,0.0,10.0,0,0,0
2013,18,United States Grand Prix,Ferrari,Fernando Alonso,Felipe Massa,32,214,5,13,10.0,0.0,1,1,1
2013,18,United States Grand Prix,Force India,Adrian Sutil,Paul di Resta,30,107,,,,,,0,
2013,18,United States Grand Prix,Force India,Paul di Resta,Adrian Sutil,27,56,,,,,,1,
2013,18,United States Grand Prix,Lotus F1,Heikki Kovalainen,Romain Grosjean,32,109,15,2,0.0,18.0,0,0,0
2013,18,United States Grand Prix,Lotus F1,Romain Grosjean,Heikki Kovalainen,27,43,2,15,18.0,0.0,1,1,1
2013,18,United States Grand Prix,Marussia,Jules Bianchi,Max Chilton,24,17,18,21,0.0,0.0,1,1,1
2013,18,United States Grand Prix,Marussia,Max Chilton,Jules Bianchi,22,17,21,18,0.0,0.0,0,0,0
2013,18,United States Grand Prix,McLaren,Jenson Button,Sergio Pérez,33,244,10,7,1.0,6.0,0,0,0
2013,18,United States Grand Prix,McLaren,Sergio Pérez,Jenson Button,23,54,7,10,6.0,1.0,1,1,1
2013,18,United States Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,28,127,4,9,12.0,2.0,1,1,1
2013,18,United States Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,28,145,9,4,2.0,12.0,0,0,0
2013,18,United States Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,37,213,3,1,15.0,25.0,0,0,0
2013,18,United States Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,26,118,1,3,25.0,15.0,1,1,1
2013,18,United States Grand Prix,Sauber,Esteban Gutiérrez,Nico Hülkenberg,22,17,14,6,0.0,8.0,0,0,0
2013,18,United States Grand Prix,Sauber,Nico Hülkenberg,Esteban Gutiérrez,26,55,6,14,8.0,0.0,1,1,1
2013,18,United States Grand Prix,Toro Rosso,Daniel Ricciardo,Jean-Éric Vergne,24,48,11,12,0.0,0.0,1,1,1
2013,18,United States Grand Prix,Toro Rosso,Jean-Éric Vergne,Daniel Ricciardo,23,37,12,11,0.0,0.0,0,0,1
2013,18,United States Grand Prix,Williams,Pastor Maldonado,Valtteri Bottas,28,56,17,8,0.0,4.0,0,0,0
2013,18,United States Grand Prix,Williams,Valtteri Bottas,Pastor Maldonado,24,17,8,17,4.0,0.0,1,1,1
2013,19,Brazilian Grand Prix,Caterham,Charles Pic,Giedo van der Garde,23,38,,,,,,1,
2013,19,Brazilian Grand Prix,Caterham,Giedo van der Garde,Charles Pic,28,18,,,,,,0,
2013,19,Brazilian Grand Prix,Ferrari,Felipe Massa,Fernando Alonso,32,190,7,3,6.0,15.0,0,0,0
2013,19,Brazilian Grand Prix,Ferrari,Fernando Alonso,Felipe Massa,32,215,3,7,15.0,6.0,1,1,1
2013,19,Brazilian Grand Prix,Force India,Adrian Sutil,Paul di Resta,30,108,13,11,0.0,0.0,0,0,0
2013,19,Brazilian Grand Prix,Force India,Paul di Resta,Adrian Sutil,27,57,11,13,0.0,0.0,1,1,1
2013,19,Brazilian Grand Prix,Lotus F1,Heikki Kovalainen,Romain Grosjean,32,110,,,,,,0,
2013,19,Brazilian Grand Prix,Lotus F1,Romain Grosjean,Heikki Kovalainen,27,44,,,,,,1,
2013,19,Brazilian Grand Prix,Marussia,Jules Bianchi,Max Chilton,24,18,17,19,0.0,0.0,1,1,1
2013,19,Brazilian Grand Prix,Marussia,Max Chilton,Jules Bianchi,22,18,19,17,0.0,0.0,0,0,0
2013,19,Brazilian Grand Prix,McLaren,Jenson Button,Sergio Pérez,33,245,4,6,12.0,8.0,1,0,1
2013,19,Brazilian Grand Prix,McLaren,Sergio Pérez,Jenson Button,23,55,6,4,8.0,12.0,0,1,0
2013,19,Brazilian Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,28,128,9,5,2.0,10.0,0,0,0
2013,19,Brazilian Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,28,146,5,9,10.0,2.0,1,1,1
2013,19,Brazilian Grand Prix,Red Bull,Mark Webber,Sebastian Vettel,37,214,2,1,18.0,25.0,0,0,1
2013,19,Brazilian Grand Prix,Red Bull,Sebastian Vettel,Mark Webber,26,119,1,2,25.0,18.0,1,1,1
2013,19,Brazilian Grand Prix,Sauber,Esteban Gutiérrez,Nico Hülkenberg,22,18,12,8,0.0,4.0,0,0,0
2013,19,Brazilian Grand Prix,Sauber,Nico Hülkenberg,Esteban Gutiérrez,26,56,8,12,4.0,0.0,1,1,1
2013,19,Brazilian Grand Prix,Toro Rosso,Daniel Ricciardo,Jean-Éric Vergne,24,49,10,15,1.0,0.0,1,1,1
2013,19,Brazilian Grand Prix,Toro Rosso,Jean-Éric Vergne,Daniel Ricciardo,23,38,15,10,0.0,1.0,0,0,0
2013,19,Brazilian Grand Prix,Williams,Pastor Maldonado,Valtteri Bottas,28,57,,,,,,0,
2013,19,Brazilian Grand Prix,Williams,Valtteri Bottas,Pastor Maldonado,24,18,,,,,,1,
2014,1,Australian Grand Prix,Caterham,Kamui Kobayashi,Marcus Ericsson,27,60,,,,,,1,
2014,1,Australian Grand Prix,Caterham,Marcus Ericsson,Kamui Kobayashi,23,0,,,,,,0,
2014,1,Australian Grand Prix,Ferrari,Fernando Alonso,Kimi Räikkönen,32,216,4,7,12.0,6.0,1,1,1
2014,1,Australian Grand Prix,Ferrari,Kimi Räikkönen,Fernando Alonso,34,193,7,4,6.0,12.0,0,0,0
2014,1,Australian Grand Prix,Force India,Nico Hülkenberg,Sergio Pérez,26,57,6,10,8.0,1.0,1,1,1
2014,1,Australian Grand Prix,Force India,Sergio Pérez,Nico Hülkenberg,24,56,10,6,1.0,8.0,0,0,0
2014,1,Australian Grand Prix,Marussia,Jules Bianchi,Max Chilton,24,19,14,13,0.0,0.0,0,0,1
2014,1,Australian Grand Prix,Marussia,Max Chilton,Jules Bianchi,22,19,13,14,0.0,0.0,1,1,1
2014,1,Australian Grand Prix,McLaren,Jenson Button,Kevin Magnussen,34,246,3,2,15.0,18.0,0,0,1
2014,1,Australian Grand Prix,McLaren,Kevin Magnussen,Jenson Button,21,0,2,3,18.0,15.0,1,1,1
2014,1,Australian Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,29,129,,,,,,1,
2014,1,Australian Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,28,147,,,,,,0,
2014,1,Australian Grand Prix,Red Bull,Daniel Ricciardo,Sebastian Vettel,24,50,,,,,,1,
2014,1,Australian Grand Prix,Red Bull,Sebastian Vettel,Daniel Ricciardo,26,120,,,,,,0,
2014,1,Australian Grand Prix,Sauber,Adrian Sutil,Esteban Gutiérrez,31,109,11,12,0.0,0.0,1,1,1
2014,1,Australian Grand Prix,Sauber,Esteban Gutiérrez,Adrian Sutil,22,19,12,11,0.0,0.0,0,0,1
2014,1,Australian Grand Prix,Toro Rosso,Daniil Kvyat,Jean-Éric Vergne,19,0,9,8,2.0,4.0,0,0,1
2014,1,Australian Grand Prix,Toro Rosso,Jean-Éric Vergne,Daniil Kvyat,23,39,8,9,4.0,2.0,1,1,1
2014,1,Australian Grand Prix,Williams,Felipe Massa,Valtteri Bottas,32,191,,,,,,1,
2014,1,Australian Grand Prix,Williams,Valtteri Bottas,Felipe Massa,24,19,,,,,,0,
2014,2,Malaysian Grand Prix,Caterham,Kamui Kobayashi,Marcus Ericsson,27,61,13,14,0.0,0.0,1,1,1
2014,2,Malaysian Grand Prix,Caterham,Marcus Ericsson,Kamui Kobayashi,23,1,14,13,0.0,0.0,0,0,1
2014,2,Malaysian Grand Prix,Ferrari,Fernando Alonso,Kimi Räikkönen,32,217,4,12,12.0,0.0,1,1,1
2014,2,Malaysian Grand Prix,Ferrari,Kimi Räikkönen,Fernando Alonso,34,194,12,4,0.0,12.0,0,0,0
2014,2,Malaysian Grand Prix,Force India,Nico Hülkenberg,Sergio Pérez,26,58,,,,,,1,
2014,2,Malaysian Grand Prix,Force India,Sergio Pérez,Nico Hülkenberg,24,57,,,,,,0,
2014,2,Malaysian Grand Prix,Lotus F1,Pastor Maldonado,Romain Grosjean,29,59,,,,,,0,
2014,2,Malaysian Grand Prix,Lotus F1,Romain Grosjean,Pastor Maldonado,27,46,,,,,,1,
2014,2,Malaysian Grand Prix,Marussia,Jules Bianchi,Max Chilton,24,20,,,,,,1,
2014,2,Malaysian Grand Prix,Marussia,Max Chilton,Jules Bianchi,22,20,,,,,,0,
2014,2,Malaysian Grand Prix,McLaren,Jenson Button,Kevin Magnussen,34,247,6,9,8.0,2.0,1,0,1
2014,2,Malaysian Grand Prix,McLaren,Kevin Magnussen,Jenson Button,21,1,9,6,2.0,8.0,0,1,0
2014,2,Malaysian Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,29,130,1,2,25.0,18.0,1,1,1
2014,2,Malaysian Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,28,148,2,1,18.0,25.0,0,0,1
2014,2,Malaysian Grand Prix,Red Bull,Daniel Ricciardo,Sebastian Vettel,24,51,,,,,,0,
2014,2,Malaysian Grand Prix,Red Bull,Sebastian Vettel,Daniel Ricciardo,26,121,,,,,,1,
2014,2,Malaysian Grand Prix,Sauber,Adrian Sutil,Esteban Gutiérrez,31,110,,,,,,0,
2014,2,Malaysian Grand Prix,Sauber,Esteban Gutiérrez,Adrian Sutil,22,20,,,,,,1,
2014,2,Malaysian Grand Prix,Toro Rosso,Daniil Kvyat,Jean-Éric Vergne,19,1,,,,,,0,
2014,2,Malaysian Grand Prix,Toro Rosso,Jean-Éric Vergne,Daniil Kvyat,23,40,,,,,,1,
2014,2,Malaysian Grand Prix,Williams,Felipe Massa,Valtteri Bottas,32,192,7,8,6.0,4.0,1,1,1
2014,2,Malaysian Grand Prix,Williams,Valtteri Bottas,Felipe Massa,24,20,8,7,4.0,6.0,0,0,1
2014,3,Bahrain Grand Prix,Caterham,Kamui Kobayashi,Marcus Ericsson,27,62,,,,,,1,
2014,3,Bahrain Grand Prix,Caterham,Marcus Ericsson,Kamui Kobayashi,23,2,,,,,,0,
2014,3,Bahrain Grand Prix,Ferrari,Fernando Alonso,Kimi Räikkönen,32,218,9,10,2.0,1.0,1,0,1
2014,3,Bahrain Grand Prix,Ferrari,Kimi Räikkönen,Fernando Alonso,34,195,10,9,1.0,2.0,0,1,1
2014,3,Bahrain Grand Prix,Force India,Nico Hülkenberg,Sergio Pérez,26,59,5,3,10.0,15.0,0,0,0
2014,3,Bahrain Grand Prix,Force India,Sergio Pérez,Nico Hülkenberg,24,57,3,5,15.0,10.0,1,1,1
2014,3,Bahrain Grand Prix,Lotus F1,Pastor Maldonado,Romain Grosjean,29,60,14,12,0.0,0.0,0,0,0
2014,3,Bahrain Grand Prix,Lotus F1,Romain Grosjean,Pastor Maldonado,27,47,12,14,0.0,0.0,1,1,1
2014,3,Bahrain Grand Prix,Marussia,Jules Bianchi,Max Chilton,24,21,16,13,0.0,0.0,0,1,0
2014,3,Bahrain Grand Prix,Marussia,Max Chilton,Jules Bianchi,22,21,13,16,0.0,0.0,1,0,1
2014,3,Bahrain Grand Prix,McLaren,Jenson Button,Kevin Magnussen,34,248,,,,,,1,
2014,3,Bahrain Grand Prix,McLaren,Kevin Magnussen,Jenson Button,21,2,,,,,,0,
2014,3,Bahrain Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,29,131,1,2,25.0,18.0,1,0,1
2014,3,Bahrain Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,28,149,2,1,18.0,25.0,0,1,1
2014,3,Bahrain Grand Prix,Red Bull,Daniel Ricciardo,Sebastian Vettel,24,52,4,6,12.0,8.0,1,1,1
2014,3,Bahrain Grand Prix,Red Bull,Sebastian Vettel,Daniel Ricciardo,26,122,6,4,8.0,12.0,0,0,0
2014,3,Bahrain Grand Prix,Sauber,Adrian Sutil,Esteban Gutiérrez,31,111,,,,,,0,
2014,3,Bahrain Grand Prix,Sauber,Esteban Gutiérrez,Adrian Sutil,22,21,,,,,,1,
2014,3,Bahrain Grand Prix,Toro Rosso,Daniil Kvyat,Jean-Éric Vergne,19,2,,,,,,1,
2014,3,Bahrain Grand Prix,Toro Rosso,Jean-Éric Vergne,Daniil Kvyat,23,41,,,,,,0,
2014,3,Bahrain Grand Prix,Williams,Felipe Massa,Valtteri Bottas,32,193,7,8,6.0,4.0,1,0,1
2014,3,Bahrain Grand Prix,Williams,Valtteri Bottas,Felipe Massa,24,21,8,7,4.0,6.0,0,1,1
2014,4,Chinese Grand Prix,Caterham,Kamui Kobayashi,Marcus Ericsson,27,63,18,20,0.0,0.0,1,1,1
2014,4,Chinese Grand Prix,Caterham,Marcus Ericsson,Kamui Kobayashi,23,3,20,18,0.0,0.0,0,0,0
2014,4,Chinese Grand Prix,Ferrari,Fernando Alonso,Kimi Räikkönen,32,219,3,8,15.0,4.0,1,1,1
2014,4,Chinese Grand Prix,Ferrari,Kimi Räikkönen,Fernando Alonso,34,196,8,3,4.0,15.0,0,0,0
2014,4,Chinese Grand Prix,Force India,Nico Hülkenberg,Sergio Pérez,26,60,6,9,8.0,2.0,1,1,1
2014,4,Chinese Grand Prix,Force India,Sergio Pérez,Nico Hülkenberg,24,58,9,6,2.0,8.0,0,0,0
2014,4,Chinese Grand Prix,Marussia,Jules Bianchi,Max Chilton,24,22,17,19,0.0,0.0,1,1,1
2014,4,Chinese Grand Prix,Marussia,Max Chilton,Jules Bianchi,22,22,19,17,0.0,0.0,0,0,0
2014,4,Chinese Grand Prix,McLaren,Jenson Button,Kevin Magnussen,34,249,11,13,0.0,0.0,1,1,1
2014,4,Chinese Grand Prix,McLaren,Kevin Magnussen,Jenson Button,21,3,13,11,0.0,0.0,0,0,0
2014,4,Chinese Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,29,132,1,2,25.0,18.0,1,1,1
2014,4,Chinese Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,28,150,2,1,18.0,25.0,0,0,1
2014,4,Chinese Grand Prix,Red Bull,Daniel Ricciardo,Sebastian Vettel,24,53,4,5,12.0,10.0,1,1,1
2014,4,Chinese Grand Prix,Red Bull,Sebastian Vettel,Daniel Ricciardo,26,123,5,4,10.0,12.0,0,0,1
2014,4,Chinese Grand Prix,Sauber,Adrian Sutil,Esteban Gutiérrez,31,112,,,,,,1,
2014,4,Chinese Grand Prix,Sauber,Esteban Gutiérrez,Adrian Sutil,22,22,,,,,,0,
2014,4,Chinese Grand Prix,Toro Rosso,Daniil Kvyat,Jean-Éric Vergne,19,3,10,12,1.0,0.0,1,0,1
2014,4,Chinese Grand Prix,Toro Rosso,Jean-Éric Vergne,Daniil Kvyat,23,42,12,10,0.0,1.0,0,1,0
2014,4,Chinese Grand Prix,Williams,Felipe Massa,Valtteri Bottas,32,194,15,7,0.0,6.0,0,1,0
2014,4,Chinese Grand Prix,Williams,Valtteri Bottas,Felipe Massa,24,22,7,15,6.0,0.0,1,0,1
2014,5,Spanish Grand Prix,Caterham,Kamui Kobayashi,Marcus Ericsson,27,64,,,,,,0,
2014,5,Spanish Grand Prix,Caterham,Marcus Ericsson,Kamui Kobayashi,23,4,,,,,,1,
2014,5,Spanish Grand Prix,Ferrari,Fernando Alonso,Kimi Räikkönen,32,220,6,7,8.0,6.0,1,0,1
2014,5,Spanish Grand Prix,Ferrari,Kimi Räikkönen,Fernando Alonso,34,197,7,6,6.0,8.0,0,1,1
2014,5,Spanish Grand Prix,Force India,Nico Hülkenberg,Sergio Pérez,26,61,10,9,1.0,2.0,0,1,1
2014,5,Spanish Grand Prix,Force India,Sergio Pérez,Nico Hülkenberg,24,59,9,10,2.0,1.0,1,0,1
2014,5,Spanish Grand Prix,Lotus F1,Pastor Maldonado,Romain Grosjean,29,62,15,8,0.0,4.0,0,,0
2014,5,Spanish Grand Prix,Lotus F1,Romain Grosjean,Pastor Maldonado,28,49,8,15,4.0,0.0,1,,1
2014,5,Spanish Grand Prix,Marussia,Jules Bianchi,Max Chilton,24,23,18,19,0.0,0.0,1,0,1
2014,5,Spanish Grand Prix,Marussia,Max Chilton,Jules Bianchi,23,23,19,18,0.0,0.0,0,1,1
2014,5,Spanish Grand Prix,McLaren,Jenson Button,Kevin Magnussen,34,250,11,12,0.0,0.0,1,1,1
2014,5,Spanish Grand Prix,McLaren,Kevin Magnussen,Jenson Button,21,4,12,11,0.0,0.0,0,0,1
2014,5,Spanish Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,29,133,1,2,25.0,18.0,1,1,1
2014,5,Spanish Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,28,151,2,1,18.0,25.0,0,0,1
2014,5,Spanish Grand Prix,Red Bull,Daniel Ricciardo,Sebastian Vettel,24,54,3,4,15.0,12.0,1,1,1
2014,5,Spanish Grand Prix,Red Bull,Sebastian Vettel,Daniel Ricciardo,26,124,4,3,12.0,15.0,0,0,1
2014,5,Spanish Grand Prix,Sauber,Adrian Sutil,Esteban Gutiérrez,31,113,17,16,0.0,0.0,0,0,1
2014,5,Spanish Grand Prix,Sauber,Esteban Gutiérrez,Adrian Sutil,22,23,16,17,0.0,0.0,1,1,1
2014,5,Spanish Grand Prix,Toro Rosso,Daniil Kvyat,Jean-Éric Vergne,20,4,,,,,,1,
2014,5,Spanish Grand Prix,Toro Rosso,Jean-Éric Vergne,Daniil Kvyat,24,43,,,,,,0,
2014,5,Spanish Grand Prix,Williams,Felipe Massa,Valtteri Bottas,33,195,13,5,0.0,10.0,0,0,0
2014,5,Spanish Grand Prix,Williams,Valtteri Bottas,Felipe Massa,24,23,5,13,10.0,0.0,1,1,1
2014,6,Monaco Grand Prix,Caterham,Kamui Kobayashi,Marcus Ericsson,27,65,13,11,0.0,0.0,0,1,0
2014,6,Monaco Grand Prix,Caterham,Marcus Ericsson,Kamui Kobayashi,23,5,11,13,0.0,0.0,1,0,1
2014,6,Monaco Grand Prix,Ferrari,Fernando Alonso,Kimi Räikkönen,32,221,4,12,12.0,0.0,1,1,1
2014,6,Monaco Grand Prix,Ferrari,Kimi Räikkönen,Fernando Alonso,34,198,12,4,0.0,12.0,0,0,0
2014,6,Monaco Grand Prix,Force India,Nico Hülkenberg,Sergio Pérez,26,62,,,,,,0,
2014,6,Monaco Grand Prix,Force India,Sergio Pérez,Nico Hülkenberg,24,60,,,,,,1,
2014,6,Monaco Grand Prix,Lotus F1,Pastor Maldonado,Romain Grosjean,29,63,,,,,,0,
2014,6,Monaco Grand Prix,Lotus F1,Romain Grosjean,Pastor Maldonado,28,50,,,,,,1,
2014,6,Monaco Grand Prix,Marussia,Jules Bianchi,Max Chilton,24,24,9,14,2.0,0.0,1,1,1
2014,6,Monaco Grand Prix,Marussia,Max Chilton,Jules Bianchi,23,24,14,9,0.0,2.0,0,0,0
2014,6,Monaco Grand Prix,McLaren,Jenson Button,Kevin Magnussen,34,251,6,10,8.0,1.0,1,0,1
2014,6,Monaco Grand Prix,McLaren,Kevin Magnussen,Jenson Button,21,5,10,6,1.0,8.0,0,1,0
2014,6,Monaco Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,29,134,2,1,18.0,25.0,0,0,1
2014,6,Monaco Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,28,152,1,2,25.0,18.0,1,1,1
2014,6,Monaco Grand Prix,Red Bull,Daniel Ricciardo,Sebastian Vettel,24,55,,,,,,1,
2014,6,Monaco Grand Prix,Red Bull,Sebastian Vettel,Daniel Ricciardo,26,125,,,,,,0,
2014,6,Monaco Grand Prix,Sauber,Adrian Sutil,Esteban Gutiérrez,31,114,,,,,,0,
2014,6,Monaco Grand Prix,Sauber,Esteban Gutiérrez,Adrian Sutil,22,24,,,,,,1,
2014,6,Monaco Grand Prix,Toro Rosso,Daniil Kvyat,Jean-Éric Vergne,20,5,,,,,,0,
2014,6,Monaco Grand Prix,Toro Rosso,Jean-Éric Vergne,Daniil Kvyat,24,44,,,,,,1,
2014,6,Monaco Grand Prix,Williams,Felipe Massa,Valtteri Bottas,33,196,,,,,,0,
2014,6,Monaco Grand Prix,Williams,Valtteri Bottas,Felipe Massa,24,24,,,,,,1,
2014,7,Canadian Grand Prix,Caterham,Kamui Kobayashi,Marcus Ericsson,27,66,,,,,,1,
2014,7,Canadian Grand Prix,Caterham,Marcus Ericsson,Kamui Kobayashi,23,6,,,,,,0,
2014,7,Canadian Grand Prix,Ferrari,Fernando Alonso,Kimi Räikkönen,32,222,6,10,8.0,1.0,1,1,1
2014,7,Canadian Grand Prix,Ferrari,Kimi Räikkönen,Fernando Alonso,34,199,10,6,1.0,8.0,0,0,0
2014,7,Canadian Grand Prix,Force India,Nico Hülkenberg,Sergio Pérez,26,63,,,,,,1,
2014,7,Canadian Grand Prix,Force India,Sergio Pérez,Nico Hülkenberg,24,61,,,,,,0,
2014,7,Canadian Grand Prix,Lotus F1,Pastor Maldonado,Romain Grosjean,29,63,,,,,,0,
2014,7,Canadian Grand Prix,Lotus F1,Romain Grosjean,Pastor Maldonado,28,51,,,,,,1,
2014,7,Canadian Grand Prix,Marussia,Jules Bianchi,Max Chilton,24,25,,,,,,0,
2014,7,Canadian Grand Prix,Marussia,Max Chilton,Jules Bianchi,23,25,,,,,,1,
2014,7,Canadian Grand Prix,McLaren,Jenson Button,Kevin Magnussen,34,252,4,9,12.0,2.0,1,1,1
2014,7,Canadian Grand Prix,McLaren,Kevin Magnussen,Jenson Button,21,6,9,4,2.0,12.0,0,0,0
2014,7,Canadian Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,29,135,,,,,,0,
2014,7,Canadian Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,28,153,,,,,,1,
2014,7,Canadian Grand Prix,Red Bull,Daniel Ricciardo,Sebastian Vettel,24,56,1,3,25.0,15.0,1,0,1
2014,7,Canadian Grand Prix,Red Bull,Sebastian Vettel,Daniel Ricciardo,26,126,3,1,15.0,25.0,0,1,0
2014,7,Canadian Grand Prix,Toro Rosso,Daniil Kvyat,Jean-Éric Vergne,20,6,,,,,,0,
2014,7,Canadian Grand Prix,Toro Rosso,Jean-Éric Vergne,Daniil Kvyat,24,45,,,,,,1,
2014,7,Canadian Grand Prix,Williams,Felipe Massa,Valtteri Bottas,33,197,,,,,,0,
2014,7,Canadian Grand Prix,Williams,Valtteri Bottas,Felipe Massa,24,25,,,,,,1,
2014,8,Austrian Grand Prix,Caterham,Kamui Kobayashi,Marcus Ericsson,27,67,16,18,0.0,0.0,1,1,1
2014,8,Austrian Grand Prix,Caterham,Marcus Ericsson,Kamui Kobayashi,23,7,18,16,0.0,0.0,0,0,0
2014,8,Austrian Grand Prix,Ferrari,Fernando Alonso,Kimi Räikkönen,32,223,5,10,10.0,1.0,1,1,1
2014,8,Austrian Grand Prix,Ferrari,Kimi Räikkönen,Fernando Alonso,34,200,10,5,1.0,10.0,0,0,0
2014,8,Austrian Grand Prix,Force India,Nico Hülkenberg,Sergio Pérez,26,64,9,6,2.0,8.0,0,1,0
2014,8,Austrian Grand Prix,Force India,Sergio Pérez,Nico Hülkenberg,24,62,6,9,8.0,2.0,1,0,1
2014,8,Austrian Grand Prix,Lotus F1,Pastor Maldonado,Romain Grosjean,29,64,12,14,0.0,0.0,1,1,1
2014,8,Austrian Grand Prix,Lotus F1,Romain Grosjean,Pastor Maldonado,28,52,14,12,0.0,0.0,0,0,0
2014,8,Austrian Grand Prix,Marussia,Jules Bianchi,Max Chilton,24,26,15,17,0.0,0.0,1,1,1
2014,8,Austrian Grand Prix,Marussia,Max Chilton,Jules Bianchi,23,26,17,15,0.0,0.0,0,0,0
2014,8,Austrian Grand Prix,McLaren,Jenson Button,Kevin Magnussen,34,253,11,7,0.0,6.0,0,0,0
2014,8,Austrian Grand Prix,McLaren,Kevin Magnussen,Jenson Button,21,7,7,11,6.0,0.0,1,1,1
2014,8,Austrian Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,29,136,2,1,18.0,25.0,0,0,1
2014,8,Austrian Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,28,154,1,2,25.0,18.0,1,1,1
2014,8,Austrian Grand Prix,Red Bull,Daniel Ricciardo,Sebastian Vettel,24,57,,,,,,1,
2014,8,Austrian Grand Prix,Red Bull,Sebastian Vettel,Daniel Ricciardo,26,127,,,,,,0,
2014,8,Austrian Grand Prix,Sauber,Adrian Sutil,Esteban Gutiérrez,31,116,13,19,0.0,0.0,1,1,1
2014,8,Austrian Grand Prix,Sauber,Esteban Gutiérrez,Adrian Sutil,22,26,19,13,0.0,0.0,0,0,0
2014,8,Austrian Grand Prix,Toro Rosso,Daniil Kvyat,Jean-Éric Vergne,20,7,,,,,,1,
2014,8,Austrian Grand Prix,Toro Rosso,Jean-Éric Vergne,Daniil Kvyat,24,46,,,,,,0,
2014,8,Austrian Grand Prix,Williams,Felipe Massa,Valtteri Bottas,33,198,4,3,12.0,15.0,0,1,1
2014,8,Austrian Grand Prix,Williams,Valtteri Bottas,Felipe Massa,24,26,3,4,15.0,12.0,1,0,1
2014,9,British Grand Prix,Caterham,Kamui Kobayashi,Marcus Ericsson,27,68,,,,,,0,
2014,9,British Grand Prix,Caterham,Marcus Ericsson,Kamui Kobayashi,23,8,,,,,,1,
2014,9,British Grand Prix,Ferrari,Fernando Alonso,Kimi Räikkönen,32,224,,,,,,1,
2014,9,British Grand Prix,Ferrari,Kimi Räikkönen,Fernando Alonso,34,201,,,,,,0,
2014,9,British Grand Prix,Force India,Nico Hülkenberg,Sergio Pérez,26,65,8,11,4.0,0.0,1,1,1
2014,9,British Grand Prix,Force India,Sergio Pérez,Nico Hülkenberg,24,63,11,8,0.0,4.0,0,0,0
2014,9,British Grand Prix,Lotus F1,Pastor Maldonado,Romain Grosjean,29,65,17,12,0.0,0.0,0,0,0
2014,9,British Grand Prix,Lotus F1,Romain Grosjean,Pastor Maldonado,28,53,12,17,0.0,0.0,1,1,1
2014,9,British Grand Prix,Marussia,Jules Bianchi,Max Chilton,24,27,14,16,0.0,0.0,1,1,1
2014,9,British Grand Prix,Marussia,Max Chilton,Jules Bianchi,23,27,16,14,0.0,0.0,0,0,0
2014,9,British Grand Prix,McLaren,Jenson Button,Kevin Magnussen,34,254,4,7,12.0,6.0,1,1,1
2014,9,British Grand Prix,McLaren,Kevin Magnussen,Jenson Button,21,8,7,4,6.0,12.0,0,0,0
2014,9,British Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,29,137,,,,,,0,
2014,9,British Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,29,155,,,,,,1,
2014,9,British Grand Prix,Red Bull,Daniel Ricciardo,Sebastian Vettel,25,58,3,5,15.0,10.0,1,0,1
2014,9,British Grand Prix,Red Bull,Sebastian Vettel,Daniel Ricciardo,27,128,5,3,10.0,15.0,0,1,0
2014,9,British Grand Prix,Sauber,Adrian Sutil,Esteban Gutiérrez,31,117,,,,,,0,
2014,9,British Grand Prix,Sauber,Esteban Gutiérrez,Adrian Sutil,22,27,,,,,,1,
2014,9,British Grand Prix,Toro Rosso,Daniil Kvyat,Jean-Éric Vergne,20,8,9,10,2.0,1.0,1,1,1
2014,9,British Grand Prix,Toro Rosso,Jean-Éric Vergne,Daniil Kvyat,24,47,10,9,1.0,2.0,0,0,1
2014,9,British Grand Prix,Williams,Felipe Massa,Valtteri Bottas,33,199,,,,,,0,
2014,9,British Grand Prix,Williams,Valtteri Bottas,Felipe Massa,24,27,,,,,,1,
2014,10,German Grand Prix,Caterham,Kamui Kobayashi,Marcus Ericsson,27,69,16,18,0.0,0.0,1,,1
2014,10,German Grand Prix,Caterham,Marcus Ericsson,Kamui Kobayashi,23,9,18,16,0.0,0.0,0,,0
2014,10,German Grand Prix,Ferrari,Fernando Alonso,Kimi Räikkönen,32,225,5,11,10.0,0.0,1,1,1
2014,10,German Grand Prix,Ferrari,Kimi Räikkönen,Fernando Alonso,34,202,11,5,0.0,10.0,0,0,0
2014,10,German Grand Prix,Force India,Nico Hülkenberg,Sergio Pérez,26,66,7,10,6.0,1.0,1,1,1
2014,10,German Grand Prix,Force India,Sergio Pérez,Nico Hülkenberg,24,64,10,7,1.0,6.0,0,0,0
2014,10,German Grand Prix,Lotus F1,Pastor Maldonado,Romain Grosjean,29,66,,,,,,0,
2014,10,German Grand Prix,Lotus F1,Romain Grosjean,Pastor Maldonado,28,54,,,,,,1,
2014,10,German Grand Prix,Marussia,Jules Bianchi,Max Chilton,24,28,15,17,0.0,0.0,1,1,1
2014,10,German Grand Prix,Marussia,Max Chilton,Jules Bianchi,23,28,17,15,0.0,0.0,0,0,0
2014,10,German Grand Prix,McLaren,Jenson Button,Kevin Magnussen,34,255,8,9,4.0,2.0,1,0,1
2014,10,German Grand Prix,McLaren,Kevin Magnussen,Jenson Button,21,9,9,8,2.0,4.0,0,1,1
2014,10,German Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,29,138,3,1,15.0,25.0,0,0,0
2014,10,German Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,29,156,1,3,25.0,15.0,1,1,1
2014,10,German Grand Prix,Red Bull,Daniel Ricciardo,Sebastian Vettel,25,59,6,4,8.0,12.0,0,1,0
2014,10,German Grand Prix,Red Bull,Sebastian Vettel,Daniel Ricciardo,27,129,4,6,12.0,8.0,1,0,1
2014,10,German Grand Prix,Sauber,Adrian Sutil,Esteban Gutiérrez,31,118,,,,,,0,
2014,10,German Grand Prix,Sauber,Esteban Gutiérrez,Adrian Sutil,22,28,,,,,,1,
2014,10,German Grand Prix,Toro Rosso,Daniil Kvyat,Jean-Éric Vergne,20,9,,,,,,1,
2014,10,German Grand Prix,Toro Rosso,Jean-Éric Vergne,Daniil Kvyat,24,48,,,,,,0,
2014,10,German Grand Prix,Williams,Felipe Massa,Valtteri Bottas,33,200,,,,,,0,
2014,10,German Grand Prix,Williams,Valtteri Bottas,Felipe Massa,24,28,,,,,,1,
2014,11,Hungarian Grand Prix,Caterham,Kamui Kobayashi,Marcus Ericsson,27,70,,,,,,1,
2014,11,Hungarian Grand Prix,Caterham,Marcus Ericsson,Kamui Kobayashi,23,10,,,,,,0,
2014,11,Hungarian Grand Prix,Ferrari,Fernando Alonso,Kimi Räikkönen,32,226,2,6,18.0,8.0,1,1,1
2014,11,Hungarian Grand Prix,Ferrari,Kimi Räikkönen,Fernando Alonso,34,203,6,2,8.0,18.0,0,0,0
2014,11,Hungarian Grand Prix,Force India,Nico Hülkenberg,Sergio Pérez,26,67,,,,,,1,
2014,11,Hungarian Grand Prix,Force India,Sergio Pérez,Nico Hülkenberg,24,65,,,,,,0,
2014,11,Hungarian Grand Prix,Marussia,Jules Bianchi,Max Chilton,24,29,15,16,0.0,0.0,1,1,1
2014,11,Hungarian Grand Prix,Marussia,Max Chilton,Jules Bianchi,23,29,16,15,0.0,0.0,0,0,1
2014,11,Hungarian Grand Prix,McLaren,Jenson Button,Kevin Magnussen,34,256,10,12,1.0,0.0,1,1,1
2014,11,Hungarian Grand Prix,McLaren,Kevin Magnussen,Jenson Button,21,10,12,10,0.0,1.0,0,0,0
2014,11,Hungarian Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,29,139,3,4,15.0,12.0,1,,1
2014,11,Hungarian Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,29,157,4,3,12.0,15.0,0,,1
2014,11,Hungarian Grand Prix,Red Bull,Daniel Ricciardo,Sebastian Vettel,25,60,1,7,25.0,6.0,1,0,1
2014,11,Hungarian Grand Prix,Red Bull,Sebastian Vettel,Daniel Ricciardo,27,130,7,1,6.0,25.0,0,1,0
2014,11,Hungarian Grand Prix,Sauber,Adrian Sutil,Esteban Gutiérrez,31,119,,,,,,1,
2014,11,Hungarian Grand Prix,Sauber,Esteban Gutiérrez,Adrian Sutil,22,29,,,,,,0,
2014,11,Hungarian Grand Prix,Toro Rosso,Daniil Kvyat,Jean-Éric Vergne,20,10,14,9,0.0,2.0,0,0,0
2014,11,Hungarian Grand Prix,Toro Rosso,Jean-Éric Vergne,Daniil Kvyat,24,49,9,14,2.0,0.0,1,1,1
2014,11,Hungarian Grand Prix,Williams,Felipe Massa,Valtteri Bottas,33,201,5,8,10.0,4.0,1,0,1
2014,11,Hungarian Grand Prix,Williams,Valtteri Bottas,Felipe Massa,24,29,8,5,4.0,10.0,0,1,0
2014,12,Belgian Grand Prix,Caterham,André Lotterer,Marcus Ericsson,32,0,,,,,,1,
2014,12,Belgian Grand Prix,Caterham,Marcus Ericsson,André Lotterer,23,11,,,,,,0,
2014,12,Belgian Grand Prix,Ferrari,Fernando Alonso,Kimi Räikkönen,33,227,7,4,6.0,12.0,0,1,0
2014,12,Belgian Grand Prix,Ferrari,Kimi Räikkönen,Fernando Alonso,34,204,4,7,12.0,6.0,1,0,1
2014,12,Belgian Grand Prix,Force India,Nico Hülkenberg,Sergio Pérez,27,68,10,8,1.0,4.0,0,0,0
2014,12,Belgian Grand Prix,Force India,Sergio Pérez,Nico Hülkenberg,24,66,8,10,4.0,1.0,1,1,1
2014,12,Belgian Grand Prix,Lotus F1,Pastor Maldonado,Romain Grosjean,29,68,,,,,,0,
2014,12,Belgian Grand Prix,Lotus F1,Romain Grosjean,Pastor Maldonado,28,56,,,,,,1,
2014,12,Belgian Grand Prix,Marussia,Jules Bianchi,Max Chilton,25,30,,,,,,1,
2014,12,Belgian Grand Prix,Marussia,Max Chilton,Jules Bianchi,23,30,,,,,,0,
2014,12,Belgian Grand Prix,McLaren,Jenson Button,Kevin Magnussen,34,257,6,12,8.0,0.0,1,0,1
2014,12,Belgian Grand Prix,McLaren,Kevin Magnussen,Jenson Button,21,11,12,6,0.0,8.0,0,1,0
2014,12,Belgian Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,29,140,,,,,,0,
2014,12,Belgian Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,29,158,,,,,,1,
2014,12,Belgian Grand Prix,Red Bull,Daniel Ricciardo,Sebastian Vettel,25,61,1,5,25.0,10.0,1,0,1
2014,12,Belgian Grand Prix,Red Bull,Sebastian Vettel,Daniel Ricciardo,27,131,5,1,10.0,25.0,0,1,0
2014,12,Belgian Grand Prix,Sauber,Adrian Sutil,Esteban Gutiérrez,31,120,14,15,0.0,0.0,1,1,1
2014,12,Belgian Grand Prix,Sauber,Esteban Gutiérrez,Adrian Sutil,23,30,15,14,0.0,0.0,0,0,1
2014,12,Belgian Grand Prix,Toro Rosso,Daniil Kvyat,Jean-Éric Vergne,20,11,9,11,2.0,0.0,1,1,1
2014,12,Belgian Grand Prix,Toro Rosso,Jean-Éric Vergne,Daniil Kvyat,24,50,11,9,0.0,2.0,0,0,0
2014,12,Belgian Grand Prix,Williams,Felipe Massa,Valtteri Bottas,33,202,13,3,0.0,15.0,0,0,0
2014,12,Belgian Grand Prix,Williams,Valtteri Bottas,Felipe Massa,24,30,3,13,15.0,0.0,1,1,1
2014,13,Italian Grand Prix,Caterham,Kamui Kobayashi,Marcus Ericsson,27,71,17,20,0.0,0.0,1,1,1
2014,13,Italian Grand Prix,Caterham,Marcus Ericsson,Kamui Kobayashi,24,12,20,17,0.0,0.0,0,0,0
2014,13,Italian Grand Prix,Ferrari,Fernando Alonso,Kimi Räikkönen,33,228,,,,,,1,
2014,13,Italian Grand Prix,Ferrari,Kimi Räikkönen,Fernando Alonso,34,205,,,,,,0,
2014,13,Italian Grand Prix,Force India,Nico Hülkenberg,Sergio Pérez,27,69,12,7,0.0,6.0,0,0,0
2014,13,Italian Grand Prix,Force India,Sergio Pérez,Nico Hülkenberg,24,67,7,12,6.0,0.0,1,1,1
2014,13,Italian Grand Prix,Lotus F1,Pastor Maldonado,Romain Grosjean,29,69,14,16,0.0,0.0,1,1,1
2014,13,Italian Grand Prix,Lotus F1,Romain Grosjean,Pastor Maldonado,28,57,16,14,0.0,0.0,0,0,0
2014,13,Italian Grand Prix,Marussia,Jules Bianchi,Max Chilton,25,31,,,,,,1,
2014,13,Italian Grand Prix,Marussia,Max Chilton,Jules Bianchi,23,31,,,,,,0,
2014,13,Italian Grand Prix,McLaren,Jenson Button,Kevin Magnussen,34,258,8,10,4.0,1.0,1,0,1
2014,13,Italian Grand Prix,McLaren,Kevin Magnussen,Jenson Button,21,12,10,8,1.0,4.0,0,1,0
2014,13,Italian Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,29,141,1,2,25.0,18.0,1,1,1
2014,13,Italian Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,29,159,2,1,18.0,25.0,0,0,1
2014,13,Italian Grand Prix,Red Bull,Daniel Ricciardo,Sebastian Vettel,25,62,5,6,10.0,8.0,1,0,1
2014,13,Italian Grand Prix,Red Bull,Sebastian Vettel,Daniel Ricciardo,27,132,6,5,8.0,10.0,0,1,1
2014,13,Italian Grand Prix,Sauber,Adrian Sutil,Esteban Gutiérrez,31,121,15,19,0.0,0.0,1,1,1
2014,13,Italian Grand Prix,Sauber,Esteban Gutiérrez,Adrian Sutil,23,31,19,15,0.0,0.0,0,0,0
2014,13,Italian Grand Prix,Toro Rosso,Daniil Kvyat,Jean-Éric Vergne,20,12,11,13,0.0,0.0,1,1,1
2014,13,Italian Grand Prix,Toro Rosso,Jean-Éric Vergne,Daniil Kvyat,24,51,13,11,0.0,0.0,0,0,0
2014,13,Italian Grand Prix,Williams,Felipe Massa,Valtteri Bottas,33,203,3,4,15.0,12.0,1,0,1
2014,13,Italian Grand Prix,Williams,Valtteri Bottas,Felipe Massa,25,31,4,3,12.0,15.0,0,1,1
2014,14,Singapore Grand Prix,Caterham,Kamui Kobayashi,Marcus Ericsson,28,72,,,,,,1,
2014,14,Singapore Grand Prix,Caterham,Marcus Ericsson,Kamui Kobayashi,24,13,,,,,,0,
2014,14,Singapore Grand Prix,Ferrari,Fernando Alonso,Kimi Räikkönen,33,229,4,8,12.0,4.0,1,1,1
2014,14,Singapore Grand Prix,Ferrari,Kimi Räikkönen,Fernando Alonso,34,206,8,4,4.0,12.0,0,0,0
2014,14,Singapore Grand Prix,Force India,Nico Hülkenberg,Sergio Pérez,27,70,9,7,2.0,6.0,0,1,0
2014,14,Singapore Grand Prix,Force India,Sergio Pérez,Nico Hülkenberg,24,68,7,9,6.0,2.0,1,0,1
2014,14,Singapore Grand Prix,Lotus F1,Pastor Maldonado,Romain Grosjean,29,70,12,13,0.0,0.0,1,0,1
2014,14,Singapore Grand Prix,Lotus F1,Romain Grosjean,Pastor Maldonado,28,58,13,12,0.0,0.0,0,1,1
2014,14,Singapore Grand Prix,Marussia,Jules Bianchi,Max Chilton,25,32,16,17,0.0,0.0,1,1,1
2014,14,Singapore Grand Prix,Marussia,Max Chilton,Jules Bianchi,23,32,17,16,0.0,0.0,0,0,1
2014,14,Singapore Grand Prix,McLaren,Jenson Button,Kevin Magnussen,34,259,,,,,,0,
2014,14,Singapore Grand Prix,McLaren,Kevin Magnussen,Jenson Button,21,13,,,,,,1,
2014,14,Singapore Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,29,142,,,,,,1,
2014,14,Singapore Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,29,160,,,,,,0,
2014,14,Singapore Grand Prix,Red Bull,Daniel Ricciardo,Sebastian Vettel,25,63,3,2,15.0,18.0,0,1,1
2014,14,Singapore Grand Prix,Red Bull,Sebastian Vettel,Daniel Ricciardo,27,133,2,3,18.0,15.0,1,0,1
2014,14,Singapore Grand Prix,Sauber,Adrian Sutil,Esteban Gutiérrez,31,122,,,,,,0,
2014,14,Singapore Grand Prix,Sauber,Esteban Gutiérrez,Adrian Sutil,23,32,,,,,,1,
2014,14,Singapore Grand Prix,Toro Rosso,Daniil Kvyat,Jean-Éric Vergne,20,13,14,6,0.0,8.0,0,1,0
2014,14,Singapore Grand Prix,Toro Rosso,Jean-Éric Vergne,Daniil Kvyat,24,52,6,14,8.0,0.0,1,0,1
2014,14,Singapore Grand Prix,Williams,Felipe Massa,Valtteri Bottas,33,204,5,11,10.0,0.0,1,1,1
2014,14,Singapore Grand Prix,Williams,Valtteri Bottas,Felipe Massa,25,32,11,5,0.0,10.0,0,0,0
2014,15,Japanese Grand Prix,Caterham,Kamui Kobayashi,Marcus Ericsson,28,72,19,17,0.0,0.0,0,0,0
2014,15,Japanese Grand Prix,Caterham,Marcus Ericsson,Kamui Kobayashi,24,14,17,19,0.0,0.0,1,1,1
2014,15,Japanese Grand Prix,Ferrari,Fernando Alonso,Kimi Räikkönen,33,230,,,,,,1,
2014,15,Japanese Grand Prix,Ferrari,Kimi Räikkönen,Fernando Alonso,34,207,,,,,,0,
2014,15,Japanese Grand Prix,Force India,Nico Hülkenberg,Sergio Pérez,27,71,8,10,4.0,1.0,1,0,1
2014,15,Japanese Grand Prix,Force India,Sergio Pérez,Nico Hülkenberg,24,69,10,8,1.0,4.0,0,1,0
2014,15,Japanese Grand Prix,Lotus F1,Pastor Maldonado,Romain Grosjean,29,71,16,15,0.0,0.0,0,1,1
2014,15,Japanese Grand Prix,Lotus F1,Romain Grosjean,Pastor Maldonado,28,59,15,16,0.0,0.0,1,0,1
2014,15,Japanese Grand Prix,Marussia,Jules Bianchi,Max Chilton,25,33,,,,,,1,
2014,15,Japanese Grand Prix,Marussia,Max Chilton,Jules Bianchi,23,33,,,,,,0,
2014,15,Japanese Grand Prix,McLaren,Jenson Button,Kevin Magnussen,34,260,5,14,10.0,0.0,1,0,1
2014,15,Japanese Grand Prix,McLaren,Kevin Magnussen,Jenson Button,22,14,14,5,0.0,10.0,0,1,0
2014,15,Japanese Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,29,143,1,2,25.0,18.0,1,0,1
2014,15,Japanese Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,29,161,2,1,18.0,25.0,0,1,1
2014,15,Japanese Grand Prix,Red Bull,Daniel Ricciardo,Sebastian Vettel,25,64,4,3,12.0,15.0,0,1,1
2014,15,Japanese Grand Prix,Red Bull,Sebastian Vettel,Daniel Ricciardo,27,134,3,4,15.0,12.0,1,0,1
2014,15,Japanese Grand Prix,Sauber,Adrian Sutil,Esteban Gutiérrez,31,123,,,,,,1,
2014,15,Japanese Grand Prix,Sauber,Esteban Gutiérrez,Adrian Sutil,23,33,,,,,,0,
2014,15,Japanese Grand Prix,Toro Rosso,Daniil Kvyat,Jean-Éric Vergne,20,14,11,9,0.0,2.0,0,0,0
2014,15,Japanese Grand Prix,Toro Rosso,Jean-Éric Vergne,Daniil Kvyat,24,53,9,11,2.0,0.0,1,1,1
2014,15,Japanese Grand Prix,Williams,Felipe Massa,Valtteri Bottas,33,205,7,6,6.0,8.0,0,0,1
2014,15,Japanese Grand Prix,Williams,Valtteri Bottas,Felipe Massa,25,33,6,7,8.0,6.0,1,1,1
2014,16,Russian Grand Prix,Caterham,Kamui Kobayashi,Marcus Ericsson,28,73,,,,,,0,
2014,16,Russian Grand Prix,Caterham,Marcus Ericsson,Kamui Kobayashi,24,15,,,,,,1,
2014,16,Russian Grand Prix,Ferrari,Fernando Alonso,Kimi Räikkönen,33,231,6,9,8.0,2.0,1,1,1
2014,16,Russian Grand Prix,Ferrari,Kimi Räikkönen,Fernando Alonso,34,208,9,6,2.0,8.0,0,0,0
2014,16,Russian Grand Prix,Force India,Nico Hülkenberg,Sergio Pérez,27,72,12,10,0.0,1.0,0,1,0
2014,16,Russian Grand Prix,Force India,Sergio Pérez,Nico Hülkenberg,24,70,10,12,1.0,0.0,1,0,1
2014,16,Russian Grand Prix,Lotus F1,Pastor Maldonado,Romain Grosjean,29,72,18,17,0.0,0.0,0,0,1
2014,16,Russian Grand Prix,Lotus F1,Romain Grosjean,Pastor Maldonado,28,60,17,18,0.0,0.0,1,1,1
2014,16,Russian Grand Prix,McLaren,Jenson Button,Kevin Magnussen,34,261,4,5,12.0,10.0,1,1,1
2014,16,Russian Grand Prix,McLaren,Kevin Magnussen,Jenson Button,22,15,5,4,10.0,12.0,0,0,1
2014,16,Russian Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,29,144,1,2,25.0,18.0,1,1,1
2014,16,Russian Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,29,162,2,1,18.0,25.0,0,0,1
2014,16,Russian Grand Prix,Red Bull,Daniel Ricciardo,Sebastian Vettel,25,65,7,8,6.0,4.0,1,1,1
2014,16,Russian Grand Prix,Red Bull,Sebastian Vettel,Daniel Ricciardo,27,135,8,7,4.0,6.0,0,0,1
2014,16,Russian Grand Prix,Sauber,Adrian Sutil,Esteban Gutiérrez,31,124,16,15,0.0,0.0,0,0,1
2014,16,Russian Grand Prix,Sauber,Esteban Gutiérrez,Adrian Sutil,23,34,15,16,0.0,0.0,1,1,1
2014,16,Russian Grand Prix,Toro Rosso,Daniil Kvyat,Jean-Éric Vergne,20,15,14,13,0.0,0.0,0,1,1
2014,16,Russian Grand Prix,Toro Rosso,Jean-Éric Vergne,Daniil Kvyat,24,54,13,14,0.0,0.0,1,0,1
2014,16,Russian Grand Prix,Williams,Felipe Massa,Valtteri Bottas,33,206,11,3,0.0,15.0,0,0,0
2014,16,Russian Grand Prix,Williams,Valtteri Bottas,Felipe Massa,25,34,3,11,15.0,0.0,1,1,1
2014,17,United States Grand Prix,Ferrari,Fernando Alonso,Kimi Räikkönen,33,232,6,13,8.0,0.0,1,1,1
2014,17,United States Grand Prix,Ferrari,Kimi Räikkönen,Fernando Alonso,35,209,13,6,0.0,8.0,0,0,0
2014,17,United States Grand Prix,Force India,Nico Hülkenberg,Sergio Pérez,27,73,,,,,,0,
2014,17,United States Grand Prix,Force India,Sergio Pérez,Nico Hülkenberg,24,71,,,,,,1,
2014,17,United States Grand Prix,Lotus F1,Pastor Maldonado,Romain Grosjean,29,73,9,11,2.0,0.0,1,1,1
2014,17,United States Grand Prix,Lotus F1,Romain Grosjean,Pastor Maldonado,28,61,11,9,0.0,2.0,0,0,0
2014,17,United States Grand Prix,McLaren,Jenson Button,Kevin Magnussen,34,262,12,8,0.0,4.0,0,1,0
2014,17,United States Grand Prix,McLaren,Kevin Magnussen,Jenson Button,22,16,8,12,4.0,0.0,1,0,1
2014,17,United States Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,29,145,1,2,25.0,18.0,1,0,1
2014,17,United States Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,29,163,2,1,18.0,25.0,0,1,1
2014,17,United States Grand Prix,Red Bull,Daniel Ricciardo,Sebastian Vettel,25,66,3,7,15.0,6.0,1,1,1
2014,17,United States Grand Prix,Red Bull,Sebastian Vettel,Daniel Ricciardo,27,136,7,3,6.0,15.0,0,0,0
2014,17,United States Grand Prix,Sauber,Adrian Sutil,Esteban Gutiérrez,31,125,,,,,,1,
2014,17,United States Grand Prix,Sauber,Esteban Gutiérrez,Adrian Sutil,23,35,,,,,,0,
2014,17,United States Grand Prix,Toro Rosso,Daniil Kvyat,Jean-Éric Vergne,20,16,15,10,0.0,1.0,0,1,0
2014,17,United States Grand Prix,Toro Rosso,Jean-Éric Vergne,Daniil Kvyat,24,55,10,15,1.0,0.0,1,0,1
2014,17,United States Grand Prix,Williams,Felipe Massa,Valtteri Bottas,33,207,4,5,12.0,10.0,1,0,1
2014,17,United States Grand Prix,Williams,Valtteri Bottas,Felipe Massa,25,35,5,4,10.0,12.0,0,1,1
2014,18,Brazilian Grand Prix,Ferrari,Fernando Alonso,Kimi Räikkönen,33,233,6,7,8.0,6.0,1,1,1
2014,18,Brazilian Grand Prix,Ferrari,Kimi Räikkönen,Fernando Alonso,35,210,7,6,6.0,8.0,0,0,1
2014,18,Brazilian Grand Prix,Force India,Nico Hülkenberg,Sergio Pérez,27,74,8,15,4.0,0.0,1,1,1
2014,18,Brazilian Grand Prix,Force India,Sergio Pérez,Nico Hülkenberg,24,72,15,8,0.0,4.0,0,0,0
2014,18,Brazilian Grand Prix,Lotus F1,Pastor Maldonado,Romain Grosjean,29,74,12,17,0.0,0.0,1,0,1
2014,18,Brazilian Grand Prix,Lotus F1,Romain Grosjean,Pastor Maldonado,28,62,17,12,0.0,0.0,0,1,0
2014,18,Brazilian Grand Prix,McLaren,Jenson Button,Kevin Magnussen,34,263,4,9,12.0,2.0,1,1,1
2014,18,Brazilian Grand Prix,McLaren,Kevin Magnussen,Jenson Button,22,17,9,4,2.0,12.0,0,0,0
2014,18,Brazilian Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,29,146,2,1,18.0,25.0,0,0,1
2014,18,Brazilian Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,29,164,1,2,25.0,18.0,1,1,1
2014,18,Brazilian Grand Prix,Red Bull,Daniel Ricciardo,Sebastian Vettel,25,67,,,,,,0,
2014,18,Brazilian Grand Prix,Red Bull,Sebastian Vettel,Daniel Ricciardo,27,137,,,,,,1,
2014,18,Brazilian Grand Prix,Sauber,Adrian Sutil,Esteban Gutiérrez,31,126,16,14,0.0,0.0,0,0,0
2014,18,Brazilian Grand Prix,Sauber,Esteban Gutiérrez,Adrian Sutil,23,36,14,16,0.0,0.0,1,1,1
2014,18,Brazilian Grand Prix,Toro Rosso,Daniil Kvyat,Jean-Éric Vergne,20,17,11,13,0.0,0.0,1,1,1
2014,18,Brazilian Grand Prix,Toro Rosso,Jean-Éric Vergne,Daniil Kvyat,24,56,13,11,0.0,0.0,0,0,0
2014,18,Brazilian Grand Prix,Williams,Felipe Massa,Valtteri Bottas,33,208,3,10,15.0,1.0,1,1,1
2014,18,Brazilian Grand Prix,Williams,Valtteri Bottas,Felipe Massa,25,36,10,3,1.0,15.0,0,0,0
2014,19,Abu Dhabi Grand Prix,Caterham,Kamui Kobayashi,Will Stevens,28,74,,,,,,1,
2014,19,Abu Dhabi Grand Prix,Caterham,Will Stevens,Kamui Kobayashi,23,0,,,,,,0,
2014,19,Abu Dhabi Grand Prix,Ferrari,Fernando Alonso,Kimi Räikkönen,33,234,9,10,4.0,2.0,1,0,1
2014,19,Abu Dhabi Grand Prix,Ferrari,Kimi Räikkönen,Fernando Alonso,35,211,10,9,2.0,4.0,0,1,1
2014,19,Abu Dhabi Grand Prix,Force India,Nico Hülkenberg,Sergio Pérez,27,75,6,7,16.0,12.0,1,0,1
2014,19,Abu Dhabi Grand Prix,Force India,Sergio Pérez,Nico Hülkenberg,24,73,7,6,12.0,16.0,0,1,1
2014,19,Abu Dhabi Grand Prix,Lotus F1,Pastor Maldonado,Romain Grosjean,29,75,,,,,,0,
2014,19,Abu Dhabi Grand Prix,Lotus F1,Romain Grosjean,Pastor Maldonado,28,63,,,,,,1,
2014,19,Abu Dhabi Grand Prix,McLaren,Jenson Button,Kevin Magnussen,34,264,5,11,20.0,0.0,1,1,1
2014,19,Abu Dhabi Grand Prix,McLaren,Kevin Magnussen,Jenson Button,22,18,11,5,0.0,20.0,0,0,0
2014,19,Abu Dhabi Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,29,147,1,14,50.0,0.0,1,0,1
2014,19,Abu Dhabi Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,29,165,14,1,0.0,50.0,0,1,0
2014,19,Abu Dhabi Grand Prix,Red Bull,Daniel Ricciardo,Sebastian Vettel,25,68,4,8,24.0,8.0,1,,1
2014,19,Abu Dhabi Grand Prix,Red Bull,Sebastian Vettel,Daniel Ricciardo,27,138,8,4,8.0,24.0,0,,0
2014,19,Abu Dhabi Grand Prix,Sauber,Adrian Sutil,Esteban Gutiérrez,31,127,16,15,0.0,0.0,0,1,1
2014,19,Abu Dhabi Grand Prix,Sauber,Esteban Gutiérrez,Adrian Sutil,23,37,15,16,0.0,0.0,1,0,1
2014,19,Abu Dhabi Grand Prix,Toro Rosso,Daniil Kvyat,Jean-Éric Vergne,20,18,,,,,,1,
2014,19,Abu Dhabi Grand Prix,Toro Rosso,Jean-Éric Vergne,Daniil Kvyat,24,57,,,,,,0,
2014,19,Abu Dhabi Grand Prix,Williams,Felipe Massa,Valtteri Bottas,33,209,2,3,36.0,30.0,1,0,1
2014,19,Abu Dhabi Grand Prix,Williams,Valtteri Bottas,Felipe Massa,25,37,3,2,30.0,36.0,0,1,1
2015,1,Australian Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,35,212,,,,,,0,
2015,1,Australian Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,27,139,,,,,,1,
2015,1,Australian Grand Prix,Force India,Nico Hülkenberg,Sergio Pérez,27,76,7,10,6.0,1.0,1,1,1
2015,1,Australian Grand Prix,Force India,Sergio Pérez,Nico Hülkenberg,25,74,10,7,1.0,6.0,0,0,0
2015,1,Australian Grand Prix,Lotus F1,Pastor Maldonado,Romain Grosjean,30,76,,,,,,0,
2015,1,Australian Grand Prix,Lotus F1,Romain Grosjean,Pastor Maldonado,28,64,,,,,,1,
2015,1,Australian Grand Prix,McLaren,Jenson Button,Kevin Magnussen,35,265,,,,,,1,
2015,1,Australian Grand Prix,McLaren,Kevin Magnussen,Jenson Button,22,19,,,,,,0,
2015,1,Australian Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,30,148,1,2,25.0,18.0,1,1,1
2015,1,Australian Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,29,166,2,1,18.0,25.0,0,0,1
2015,1,Australian Grand Prix,Red Bull,Daniel Ricciardo,Daniil Kvyat,25,69,,,,,,1,
2015,1,Australian Grand Prix,Red Bull,Daniil Kvyat,Daniel Ricciardo,20,19,,,,,,0,
2015,1,Australian Grand Prix,Sauber,Felipe Nasr,Marcus Ericsson,22,0,5,8,10.0,4.0,1,1,1
2015,1,Australian Grand Prix,Sauber,Marcus Ericsson,Felipe Nasr,24,16,8,5,4.0,10.0,0,0,0
2015,1,Australian Grand Prix,Toro Rosso,Carlos Sainz,Max Verstappen,20,0,,,,,,1,
2015,1,Australian Grand Prix,Toro Rosso,Max Verstappen,Carlos Sainz,17,0,,,,,,0,
2015,1,Australian Grand Prix,Williams,Felipe Massa,Valtteri Bottas,33,210,,,,,,1,
2015,1,Australian Grand Prix,Williams,Valtteri Bottas,Felipe Massa,25,38,,,,,,0,
2015,2,Malaysian Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,35,213,4,1,12.0,25.0,0,0,0
2015,2,Malaysian Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,27,140,1,4,25.0,12.0,1,1,1
2015,2,Malaysian Grand Prix,Force India,Nico Hülkenberg,Sergio Pérez,27,77,14,13,0.0,0.0,0,1,1
2015,2,Malaysian Grand Prix,Force India,Sergio Pérez,Nico Hülkenberg,25,75,13,14,0.0,0.0,1,0,1
2015,2,Malaysian Grand Prix,Lotus F1,Pastor Maldonado,Romain Grosjean,30,77,,,,,,0,
2015,2,Malaysian Grand Prix,Lotus F1,Romain Grosjean,Pastor Maldonado,28,65,,,,,,1,
2015,2,Malaysian Grand Prix,McLaren,Fernando Alonso,Jenson Button,33,235,,,,,,0,
2015,2,Malaysian Grand Prix,McLaren,Jenson Button,Fernando Alonso,35,266,,,,,,1,
2015,2,Malaysian Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,30,149,2,3,18.0,15.0,1,1,1
2015,2,Malaysian Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,29,167,3,2,15.0,18.0,0,0,1
2015,2,Malaysian Grand Prix,Red Bull,Daniel Ricciardo,Daniil Kvyat,25,70,10,9,1.0,2.0,0,1,1
2015,2,Malaysian Grand Prix,Red Bull,Daniil Kvyat,Daniel Ricciardo,20,19,9,10,2.0,1.0,1,0,1
2015,2,Malaysian Grand Prix,Sauber,Felipe Nasr,Marcus Ericsson,22,1,,,,,,0,
2015,2,Malaysian Grand Prix,Sauber,Marcus Ericsson,Felipe Nasr,24,17,,,,,,1,
2015,2,Malaysian Grand Prix,Toro Rosso,Carlos Sainz,Max Verstappen,20,1,8,7,4.0,6.0,0,0,1
2015,2,Malaysian Grand Prix,Toro Rosso,Max Verstappen,Carlos Sainz,17,1,7,8,6.0,4.0,1,1,1
2015,2,Malaysian Grand Prix,Williams,Felipe Massa,Valtteri Bottas,33,211,6,5,8.0,10.0,0,1,1
2015,2,Malaysian Grand Prix,Williams,Valtteri Bottas,Felipe Massa,25,38,5,6,10.0,8.0,1,0,1
2015,3,Chinese Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,35,214,4,3,12.0,15.0,0,0,1
2015,3,Chinese Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,27,141,3,4,15.0,12.0,1,1,1
2015,3,Chinese Grand Prix,Force India,Nico Hülkenberg,Sergio Pérez,27,78,,,,,,0,
2015,3,Chinese Grand Prix,Force India,Sergio Pérez,Nico Hülkenberg,25,76,,,,,,1,
2015,3,Chinese Grand Prix,Lotus F1,Pastor Maldonado,Romain Grosjean,30,78,,,,,,0,
2015,3,Chinese Grand Prix,Lotus F1,Romain Grosjean,Pastor Maldonado,28,66,,,,,,1,
2015,3,Chinese Grand Prix,Manor Marussia,Roberto Merhi,Will Stevens,24,1,16,15,0.0,0.0,0,0,1
2015,3,Chinese Grand Prix,Manor Marussia,Will Stevens,Roberto Merhi,23,1,15,16,0.0,0.0,1,1,1
2015,3,Chinese Grand Prix,McLaren,Fernando Alonso,Jenson Button,33,236,12,14,0.0,0.0,1,0,1
2015,3,Chinese Grand Prix,McLaren,Jenson Button,Fernando Alonso,35,267,14,12,0.0,0.0,0,1,0
2015,3,Chinese Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,30,150,1,2,25.0,18.0,1,1,1
2015,3,Chinese Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,29,168,2,1,18.0,25.0,0,0,1
2015,3,Chinese Grand Prix,Red Bull,Daniel Ricciardo,Daniil Kvyat,25,71,,,,,,1,
2015,3,Chinese Grand Prix,Red Bull,Daniil Kvyat,Daniel Ricciardo,20,20,,,,,,0,
2015,3,Chinese Grand Prix,Sauber,Felipe Nasr,Marcus Ericsson,22,2,8,10,4.0,1.0,1,1,1
2015,3,Chinese Grand Prix,Sauber,Marcus Ericsson,Felipe Nasr,24,18,10,8,1.0,4.0,0,0,0
2015,3,Chinese Grand Prix,Toro Rosso,Carlos Sainz,Max Verstappen,20,2,,,,,,0,
2015,3,Chinese Grand Prix,Toro Rosso,Max Verstappen,Carlos Sainz,17,2,,,,,,1,
2015,3,Chinese Grand Prix,Williams,Felipe Massa,Valtteri Bottas,33,212,5,6,10.0,8.0,1,1,1
2015,3,Chinese Grand Prix,Williams,Valtteri Bottas,Felipe Massa,25,39,6,5,8.0,10.0,0,0,1
2015,4,Bahrain Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,35,215,2,5,18.0,10.0,1,0,1
2015,4,Bahrain Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,27,142,5,2,10.0,18.0,0,1,0
2015,4,Bahrain Grand Prix,Force India,Nico Hülkenberg,Sergio Pérez,27,79,13,8,0.0,4.0,0,1,0
2015,4,Bahrain Grand Prix,Force India,Sergio Pérez,Nico Hülkenberg,25,77,8,13,4.0,0.0,1,0,1
2015,4,Bahrain Grand Prix,Lotus F1,Pastor Maldonado,Romain Grosjean,30,79,15,7,0.0,6.0,0,0,0
2015,4,Bahrain Grand Prix,Lotus F1,Romain Grosjean,Pastor Maldonado,29,67,7,15,6.0,0.0,1,1,1
2015,4,Bahrain Grand Prix,Manor Marussia,Roberto Merhi,Will Stevens,24,2,17,16,0.0,0.0,0,0,1
2015,4,Bahrain Grand Prix,Manor Marussia,Will Stevens,Roberto Merhi,23,2,16,17,0.0,0.0,1,1,1
2015,4,Bahrain Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,30,151,1,3,25.0,15.0,1,1,1
2015,4,Bahrain Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,29,169,3,1,15.0,25.0,0,0,0
2015,4,Bahrain Grand Prix,Red Bull,Daniel Ricciardo,Daniil Kvyat,25,72,6,9,8.0,2.0,1,1,1
2015,4,Bahrain Grand Prix,Red Bull,Daniil Kvyat,Daniel Ricciardo,20,21,9,6,2.0,8.0,0,0,0
2015,4,Bahrain Grand Prix,Sauber,Felipe Nasr,Marcus Ericsson,22,3,12,14,0.0,0.0,1,1,1
2015,4,Bahrain Grand Prix,Sauber,Marcus Ericsson,Felipe Nasr,24,19,14,12,0.0,0.0,0,0,0
2015,4,Bahrain Grand Prix,Toro Rosso,Carlos Sainz,Max Verstappen,20,3,,,,,,1,
2015,4,Bahrain Grand Prix,Toro Rosso,Max Verstappen,Carlos Sainz,17,3,,,,,,0,
2015,4,Bahrain Grand Prix,Williams,Felipe Massa,Valtteri Bottas,33,213,10,4,1.0,12.0,0,0,0
2015,4,Bahrain Grand Prix,Williams,Valtteri Bottas,Felipe Massa,25,40,4,10,12.0,1.0,1,1,1
2015,5,Spanish Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,35,216,5,3,10.0,15.0,0,0,0
2015,5,Spanish Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,27,143,3,5,15.0,10.0,1,1,1
2015,5,Spanish Grand Prix,Force India,Nico Hülkenberg,Sergio Pérez,27,80,15,13,0.0,0.0,0,1,0
2015,5,Spanish Grand Prix,Force India,Sergio Pérez,Nico Hülkenberg,25,78,13,15,0.0,0.0,1,0,1
2015,5,Spanish Grand Prix,Lotus F1,Pastor Maldonado,Romain Grosjean,30,80,,,,,,0,
2015,5,Spanish Grand Prix,Lotus F1,Romain Grosjean,Pastor Maldonado,29,68,,,,,,1,
2015,5,Spanish Grand Prix,Manor Marussia,Roberto Merhi,Will Stevens,24,3,18,17,0.0,0.0,0,0,1
2015,5,Spanish Grand Prix,Manor Marussia,Will Stevens,Roberto Merhi,23,3,17,18,0.0,0.0,1,1,1
2015,5,Spanish Grand Prix,McLaren,Fernando Alonso,Jenson Button,33,238,,,,,,1,
2015,5,Spanish Grand Prix,McLaren,Jenson Button,Fernando Alonso,35,268,,,,,,0,
2015,5,Spanish Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,30,152,2,1,18.0,25.0,0,0,1
2015,5,Spanish Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,29,170,1,2,25.0,18.0,1,1,1
2015,5,Spanish Grand Prix,Red Bull,Daniel Ricciardo,Daniil Kvyat,25,73,7,10,6.0,1.0,1,0,1
2015,5,Spanish Grand Prix,Red Bull,Daniil Kvyat,Daniel Ricciardo,21,22,10,7,1.0,6.0,0,1,0
2015,5,Spanish Grand Prix,Sauber,Felipe Nasr,Marcus Ericsson,22,4,12,14,0.0,0.0,1,1,1
2015,5,Spanish Grand Prix,Sauber,Marcus Ericsson,Felipe Nasr,24,20,14,12,0.0,0.0,0,0,0
2015,5,Spanish Grand Prix,Toro Rosso,Carlos Sainz,Max Verstappen,20,4,9,11,2.0,0.0,1,1,1
2015,5,Spanish Grand Prix,Toro Rosso,Max Verstappen,Carlos Sainz,17,4,11,9,0.0,2.0,0,0,0
2015,5,Spanish Grand Prix,Williams,Felipe Massa,Valtteri Bottas,34,214,6,4,8.0,12.0,0,0,0
2015,5,Spanish Grand Prix,Williams,Valtteri Bottas,Felipe Massa,25,41,4,6,12.0,8.0,1,1,1
2015,6,Monaco Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,35,217,6,2,8.0,18.0,0,0,0
2015,6,Monaco Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,27,144,2,6,18.0,8.0,1,1,1
2015,6,Monaco Grand Prix,Force India,Nico Hülkenberg,Sergio Pérez,27,81,11,7,0.0,6.0,0,0,0
2015,6,Monaco Grand Prix,Force India,Sergio Pérez,Nico Hülkenberg,25,79,7,11,6.0,0.0,1,1,1
2015,6,Monaco Grand Prix,Lotus F1,Pastor Maldonado,Romain Grosjean,30,81,,,,,,1,
2015,6,Monaco Grand Prix,Lotus F1,Romain Grosjean,Pastor Maldonado,29,69,,,,,,0,
2015,6,Monaco Grand Prix,Manor Marussia,Roberto Merhi,Will Stevens,24,4,16,17,0.0,0.0,1,0,1
2015,6,Monaco Grand Prix,Manor Marussia,Will Stevens,Roberto Merhi,23,4,17,16,0.0,0.0,0,1,1
2015,6,Monaco Grand Prix,McLaren,Fernando Alonso,Jenson Button,33,239,,,,,,0,
2015,6,Monaco Grand Prix,McLaren,Jenson Button,Fernando Alonso,35,269,,,,,,1,
2015,6,Monaco Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,30,153,3,1,15.0,25.0,0,1,0
2015,6,Monaco Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,29,171,1,3,25.0,15.0,1,0,1
2015,6,Monaco Grand Prix,Red Bull,Daniel Ricciardo,Daniil Kvyat,25,74,5,4,10.0,12.0,0,1,1
2015,6,Monaco Grand Prix,Red Bull,Daniil Kvyat,Daniel Ricciardo,21,23,4,5,12.0,10.0,1,0,1
2015,6,Monaco Grand Prix,Sauber,Felipe Nasr,Marcus Ericsson,22,5,9,13,2.0,0.0,1,1,1
2015,6,Monaco Grand Prix,Sauber,Marcus Ericsson,Felipe Nasr,24,21,13,9,0.0,2.0,0,0,0
2015,6,Monaco Grand Prix,Toro Rosso,Carlos Sainz,Max Verstappen,20,5,,,,,,1,
2015,6,Monaco Grand Prix,Toro Rosso,Max Verstappen,Carlos Sainz,17,5,,,,,,0,
2015,6,Monaco Grand Prix,Williams,Felipe Massa,Valtteri Bottas,34,215,15,14,0.0,0.0,0,1,1
2015,6,Monaco Grand Prix,Williams,Valtteri Bottas,Felipe Massa,25,42,14,15,0.0,0.0,1,0,1
2015,7,Canadian Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,35,218,4,5,12.0,10.0,1,1,1
2015,7,Canadian Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,27,145,5,4,10.0,12.0,0,0,1
2015,7,Canadian Grand Prix,Force India,Nico Hülkenberg,Sergio Pérez,27,82,8,11,4.0,0.0,1,1,1
2015,7,Canadian Grand Prix,Force India,Sergio Pérez,Nico Hülkenberg,25,80,11,8,0.0,4.0,0,0,0
2015,7,Canadian Grand Prix,Lotus F1,Pastor Maldonado,Romain Grosjean,30,82,7,10,6.0,1.0,1,0,1
2015,7,Canadian Grand Prix,Lotus F1,Romain Grosjean,Pastor Maldonado,29,70,10,7,1.0,6.0,0,1,0
2015,7,Canadian Grand Prix,Manor Marussia,Roberto Merhi,Will Stevens,24,5,,,,,,1,
2015,7,Canadian Grand Prix,Manor Marussia,Will Stevens,Roberto Merhi,23,5,,,,,,0,
2015,7,Canadian Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,30,154,1,2,25.0,18.0,1,1,1
2015,7,Canadian Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,29,172,2,1,18.0,25.0,0,0,1
2015,7,Canadian Grand Prix,Red Bull,Daniel Ricciardo,Daniil Kvyat,25,75,13,9,0.0,2.0,0,0,0
2015,7,Canadian Grand Prix,Red Bull,Daniil Kvyat,Daniel Ricciardo,21,24,9,13,2.0,0.0,1,1,1
2015,7,Canadian Grand Prix,Sauber,Felipe Nasr,Marcus Ericsson,22,6,16,14,0.0,0.0,0,0,0
2015,7,Canadian Grand Prix,Sauber,Marcus Ericsson,Felipe Nasr,24,22,14,16,0.0,0.0,1,1,1
2015,7,Canadian Grand Prix,Toro Rosso,Carlos Sainz,Max Verstappen,20,6,12,15,0.0,0.0,1,1,1
2015,7,Canadian Grand Prix,Toro Rosso,Max Verstappen,Carlos Sainz,17,6,15,12,0.0,0.0,0,0,0
2015,7,Canadian Grand Prix,Williams,Felipe Massa,Valtteri Bottas,34,216,6,3,8.0,15.0,0,0,0
2015,7,Canadian Grand Prix,Williams,Valtteri Bottas,Felipe Massa,25,43,3,6,15.0,8.0,1,1,1
2015,8,Austrian Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,35,219,,,,,,0,
2015,8,Austrian Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,27,146,,,,,,1,
2015,8,Austrian Grand Prix,Force India,Nico Hülkenberg,Sergio Pérez,27,83,6,9,8.0,2.0,1,1,1
2015,8,Austrian Grand Prix,Force India,Sergio Pérez,Nico Hülkenberg,25,81,9,6,2.0,8.0,0,0,0
2015,8,Austrian Grand Prix,Lotus F1,Pastor Maldonado,Romain Grosjean,30,83,,,,,,0,
2015,8,Austrian Grand Prix,Lotus F1,Romain Grosjean,Pastor Maldonado,29,71,,,,,,1,
2015,8,Austrian Grand Prix,Manor Marussia,Roberto Merhi,Will Stevens,24,6,,,,,,1,
2015,8,Austrian Grand Prix,Manor Marussia,Will Stevens,Roberto Merhi,23,6,,,,,,0,
2015,8,Austrian Grand Prix,McLaren,Fernando Alonso,Jenson Button,33,241,,,,,,1,
2015,8,Austrian Grand Prix,McLaren,Jenson Button,Fernando Alonso,35,271,,,,,,0,
2015,8,Austrian Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,30,155,2,1,18.0,25.0,0,1,1
2015,8,Austrian Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,29,173,1,2,25.0,18.0,1,0,1
2015,8,Austrian Grand Prix,Red Bull,Daniel Ricciardo,Daniil Kvyat,25,76,10,12,1.0,0.0,1,0,1
2015,8,Austrian Grand Prix,Red Bull,Daniil Kvyat,Daniel Ricciardo,21,25,12,10,0.0,1.0,0,1,0
2015,8,Austrian Grand Prix,Sauber,Felipe Nasr,Marcus Ericsson,22,7,11,13,0.0,0.0,1,1,1
2015,8,Austrian Grand Prix,Sauber,Marcus Ericsson,Felipe Nasr,24,23,13,11,0.0,0.0,0,0,0
2015,8,Austrian Grand Prix,Toro Rosso,Carlos Sainz,Max Verstappen,20,7,,,,,,0,
2015,8,Austrian Grand Prix,Toro Rosso,Max Verstappen,Carlos Sainz,17,7,,,,,,1,
2015,8,Austrian Grand Prix,Williams,Felipe Massa,Valtteri Bottas,34,217,3,5,15.0,10.0,1,1,1
2015,8,Austrian Grand Prix,Williams,Valtteri Bottas,Felipe Massa,25,44,5,3,10.0,15.0,0,0,0
2015,9,British Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,35,220,8,3,4.0,15.0,0,1,0
2015,9,British Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,28,147,3,8,15.0,4.0,1,0,1
2015,9,British Grand Prix,Force India,Nico Hülkenberg,Sergio Pérez,27,84,7,9,6.0,2.0,1,1,1
2015,9,British Grand Prix,Force India,Sergio Pérez,Nico Hülkenberg,25,82,9,7,2.0,6.0,0,0,0
2015,9,British Grand Prix,Lotus F1,Pastor Maldonado,Romain Grosjean,30,84,,,,,,0,
2015,9,British Grand Prix,Lotus F1,Romain Grosjean,Pastor Maldonado,29,72,,,,,,1,
2015,9,British Grand Prix,Manor Marussia,Roberto Merhi,Will Stevens,24,7,12,13,0.0,0.0,1,0,1
2015,9,British Grand Prix,Manor Marussia,Will Stevens,Roberto Merhi,24,7,13,12,0.0,0.0,0,1,1
2015,9,British Grand Prix,McLaren,Fernando Alonso,Jenson Button,33,242,,,,,,1,
2015,9,British Grand Prix,McLaren,Jenson Button,Fernando Alonso,35,272,,,,,,0,
2015,9,British Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,30,156,1,2,25.0,18.0,1,1,1
2015,9,British Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,30,174,2,1,18.0,25.0,0,0,1
2015,9,British Grand Prix,Red Bull,Daniel Ricciardo,Daniil Kvyat,26,77,,,,,,0,
2015,9,British Grand Prix,Red Bull,Daniil Kvyat,Daniel Ricciardo,21,26,,,,,,1,
2015,9,British Grand Prix,Sauber,Felipe Nasr,Marcus Ericsson,22,8,,,,,,0,
2015,9,British Grand Prix,Sauber,Marcus Ericsson,Felipe Nasr,24,24,,,,,,1,
2015,9,British Grand Prix,Toro Rosso,Carlos Sainz,Max Verstappen,20,8,,,,,,1,
2015,9,British Grand Prix,Toro Rosso,Max Verstappen,Carlos Sainz,17,8,,,,,,0,
2015,9,British Grand Prix,Williams,Felipe Massa,Valtteri Bottas,34,218,4,5,12.0,10.0,1,1,1
2015,9,British Grand Prix,Williams,Valtteri Bottas,Felipe Massa,25,45,5,4,10.0,12.0,0,0,1
2015,10,Hungarian Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,35,221,,,,,,0,
2015,10,Hungarian Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,28,148,,,,,,1,
2015,10,Hungarian Grand Prix,Force India,Nico Hülkenberg,Sergio Pérez,27,85,,,,,,1,
2015,10,Hungarian Grand Prix,Force India,Sergio Pérez,Nico Hülkenberg,25,83,,,,,,0,
2015,10,Hungarian Grand Prix,Lotus F1,Pastor Maldonado,Romain Grosjean,30,85,14,7,0.0,6.0,0,0,0
2015,10,Hungarian Grand Prix,Lotus F1,Romain Grosjean,Pastor Maldonado,29,73,7,14,6.0,0.0,1,1,1
2015,10,Hungarian Grand Prix,Manor Marussia,Roberto Merhi,Will Stevens,24,8,15,16,0.0,0.0,1,1,1
2015,10,Hungarian Grand Prix,Manor Marussia,Will Stevens,Roberto Merhi,24,8,16,15,0.0,0.0,0,0,1
2015,10,Hungarian Grand Prix,McLaren,Fernando Alonso,Jenson Button,33,243,5,9,10.0,2.0,1,1,1
2015,10,Hungarian Grand Prix,McLaren,Jenson Button,Fernando Alonso,35,273,9,5,2.0,10.0,0,0,0
2015,10,Hungarian Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,30,157,6,8,8.0,4.0,1,1,1
2015,10,Hungarian Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,30,175,8,6,4.0,8.0,0,0,0
2015,10,Hungarian Grand Prix,Red Bull,Daniel Ricciardo,Daniil Kvyat,26,78,3,2,15.0,18.0,0,1,1
2015,10,Hungarian Grand Prix,Red Bull,Daniil Kvyat,Daniel Ricciardo,21,27,2,3,18.0,15.0,1,0,1
2015,10,Hungarian Grand Prix,Sauber,Felipe Nasr,Marcus Ericsson,22,8,11,10,0.0,1.0,0,0,1
2015,10,Hungarian Grand Prix,Sauber,Marcus Ericsson,Felipe Nasr,24,25,10,11,1.0,0.0,1,1,1
2015,10,Hungarian Grand Prix,Toro Rosso,Carlos Sainz,Max Verstappen,20,9,,,,,,0,
2015,10,Hungarian Grand Prix,Toro Rosso,Max Verstappen,Carlos Sainz,17,9,,,,,,1,
2015,10,Hungarian Grand Prix,Williams,Felipe Massa,Valtteri Bottas,34,219,12,13,0.0,0.0,1,0,1
2015,10,Hungarian Grand Prix,Williams,Valtteri Bottas,Felipe Massa,25,46,13,12,0.0,0.0,0,1,1
2015,11,Belgian Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,35,222,,,,,,0,
2015,11,Belgian Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,28,149,,,,,,1,
2015,11,Belgian Grand Prix,Force India,Nico Hülkenberg,Sergio Pérez,28,86,,,,,,0,
2015,11,Belgian Grand Prix,Force India,Sergio Pérez,Nico Hülkenberg,25,84,,,,,,1,
2015,11,Belgian Grand Prix,Lotus F1,Pastor Maldonado,Romain Grosjean,30,86,,,,,,0,
2015,11,Belgian Grand Prix,Lotus F1,Romain Grosjean,Pastor Maldonado,29,74,,,,,,1,
2015,11,Belgian Grand Prix,Manor Marussia,Roberto Merhi,Will Stevens,24,9,15,16,0.0,0.0,1,0,1
2015,11,Belgian Grand Prix,Manor Marussia,Will Stevens,Roberto Merhi,24,9,16,15,0.0,0.0,0,1,1
2015,11,Belgian Grand Prix,McLaren,Fernando Alonso,Jenson Button,34,244,13,14,0.0,0.0,1,0,1
2015,11,Belgian Grand Prix,McLaren,Jenson Button,Fernando Alonso,35,274,14,13,0.0,0.0,0,1,1
2015,11,Belgian Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,30,158,1,2,25.0,18.0,1,1,1
2015,11,Belgian Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,30,176,2,1,18.0,25.0,0,0,1
2015,11,Belgian Grand Prix,Red Bull,Daniel Ricciardo,Daniil Kvyat,26,79,,,,,,1,
2015,11,Belgian Grand Prix,Red Bull,Daniil Kvyat,Daniel Ricciardo,21,28,,,,,,0,
2015,11,Belgian Grand Prix,Sauber,Felipe Nasr,Marcus Ericsson,23,9,11,10,0.0,1.0,0,0,1
2015,11,Belgian Grand Prix,Sauber,Marcus Ericsson,Felipe Nasr,24,26,10,11,1.0,0.0,1,1,1
2015,11,Belgian Grand Prix,Toro Rosso,Carlos Sainz,Max Verstappen,20,10,,,,,,1,
2015,11,Belgian Grand Prix,Toro Rosso,Max Verstappen,Carlos Sainz,17,10,,,,,,0,
2015,11,Belgian Grand Prix,Williams,Felipe Massa,Valtteri Bottas,34,220,,,,,,0,
2015,11,Belgian Grand Prix,Williams,Valtteri Bottas,Felipe Massa,25,47,,,,,,1,
2015,12,Italian Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,35,223,5,2,10.0,18.0,0,1,0
2015,12,Italian Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,28,150,2,5,18.0,10.0,1,0,1
2015,12,Italian Grand Prix,Force India,Nico Hülkenberg,Sergio Pérez,28,86,7,6,6.0,8.0,0,0,1
2015,12,Italian Grand Prix,Force India,Sergio Pérez,Nico Hülkenberg,25,85,6,7,8.0,6.0,1,1,1
2015,12,Italian Grand Prix,Lotus F1,Pastor Maldonado,Romain Grosjean,30,87,,,,,,0,
2015,12,Italian Grand Prix,Lotus F1,Romain Grosjean,Pastor Maldonado,29,75,,,,,,1,
2015,12,Italian Grand Prix,Manor Marussia,Roberto Merhi,Will Stevens,24,10,16,15,0.0,0.0,0,0,1
2015,12,Italian Grand Prix,Manor Marussia,Will Stevens,Roberto Merhi,24,10,15,16,0.0,0.0,1,1,1
2015,12,Italian Grand Prix,McLaren,Fernando Alonso,Jenson Button,34,245,18,14,0.0,0.0,0,0,0
2015,12,Italian Grand Prix,McLaren,Jenson Button,Fernando Alonso,35,275,14,18,0.0,0.0,1,1,1
2015,12,Italian Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,30,159,1,17,25.0,0.0,1,1,1
2015,12,Italian Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,30,177,17,1,0.0,25.0,0,0,0
2015,12,Italian Grand Prix,Red Bull,Daniel Ricciardo,Daniil Kvyat,26,80,8,10,4.0,1.0,1,0,1
2015,12,Italian Grand Prix,Red Bull,Daniil Kvyat,Daniel Ricciardo,21,29,10,8,1.0,4.0,0,1,0
2015,12,Italian Grand Prix,Sauber,Felipe Nasr,Marcus Ericsson,23,10,13,9,0.0,2.0,0,0,0
2015,12,Italian Grand Prix,Sauber,Marcus Ericsson,Felipe Nasr,25,27,9,13,2.0,0.0,1,1,1
2015,12,Italian Grand Prix,Toro Rosso,Carlos Sainz,Max Verstappen,21,11,11,12,0.0,0.0,1,,1
2015,12,Italian Grand Prix,Toro Rosso,Max Verstappen,Carlos Sainz,17,11,12,11,0.0,0.0,0,,1
2015,12,Italian Grand Prix,Williams,Felipe Massa,Valtteri Bottas,34,221,3,4,15.0,12.0,1,1,1
2015,12,Italian Grand Prix,Williams,Valtteri Bottas,Felipe Massa,26,48,4,3,12.0,15.0,0,0,1
2015,13,Singapore Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,35,224,3,1,15.0,25.0,0,0,0
2015,13,Singapore Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,28,151,1,3,25.0,15.0,1,1,1
2015,13,Singapore Grand Prix,Force India,Nico Hülkenberg,Sergio Pérez,28,87,,,,,,1,
2015,13,Singapore Grand Prix,Force India,Sergio Pérez,Nico Hülkenberg,25,86,,,,,,0,
2015,13,Singapore Grand Prix,Lotus F1,Pastor Maldonado,Romain Grosjean,30,88,,,,,,0,
2015,13,Singapore Grand Prix,Lotus F1,Romain Grosjean,Pastor Maldonado,29,76,,,,,,1,
2015,13,Singapore Grand Prix,Manor Marussia,Alexander Rossi,Will Stevens,23,0,14,15,0.0,0.0,1,0,1
2015,13,Singapore Grand Prix,Manor Marussia,Will Stevens,Alexander Rossi,24,11,15,14,0.0,0.0,0,1,1
2015,13,Singapore Grand Prix,McLaren,Fernando Alonso,Jenson Button,34,246,,,,,,1,
2015,13,Singapore Grand Prix,McLaren,Jenson Button,Fernando Alonso,35,276,,,,,,0,
2015,13,Singapore Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,30,160,,,,,,1,
2015,13,Singapore Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,30,178,,,,,,0,
2015,13,Singapore Grand Prix,Red Bull,Daniel Ricciardo,Daniil Kvyat,26,81,2,6,18.0,8.0,1,1,1
2015,13,Singapore Grand Prix,Red Bull,Daniil Kvyat,Daniel Ricciardo,21,30,6,2,8.0,18.0,0,0,0
2015,13,Singapore Grand Prix,Sauber,Felipe Nasr,Marcus Ericsson,23,11,10,11,1.0,0.0,1,1,1
2015,13,Singapore Grand Prix,Sauber,Marcus Ericsson,Felipe Nasr,25,28,11,10,0.0,1.0,0,0,1
2015,13,Singapore Grand Prix,Toro Rosso,Carlos Sainz,Max Verstappen,21,12,9,8,2.0,4.0,0,0,1
2015,13,Singapore Grand Prix,Toro Rosso,Max Verstappen,Carlos Sainz,17,12,8,9,4.0,2.0,1,1,1
2015,13,Singapore Grand Prix,Williams,Felipe Massa,Valtteri Bottas,34,222,,,,,,0,
2015,13,Singapore Grand Prix,Williams,Valtteri Bottas,Felipe Massa,26,49,,,,,,1,
2015,14,Japanese Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,35,225,4,3,12.0,15.0,0,0,1
2015,14,Japanese Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,28,152,3,4,15.0,12.0,1,1,1
2015,14,Japanese Grand Prix,Force India,Nico Hülkenberg,Sergio Pérez,28,88,6,12,8.0,0.0,1,0,1
2015,14,Japanese Grand Prix,Force India,Sergio Pérez,Nico Hülkenberg,25,87,12,6,0.0,8.0,0,1,0
2015,14,Japanese Grand Prix,Lotus F1,Pastor Maldonado,Romain Grosjean,30,89,8,7,4.0,6.0,0,0,1
2015,14,Japanese Grand Prix,Lotus F1,Romain Grosjean,Pastor Maldonado,29,77,7,8,6.0,4.0,1,1,1
2015,14,Japanese Grand Prix,Manor Marussia,Alexander Rossi,Will Stevens,24,1,18,19,0.0,0.0,1,0,1
2015,14,Japanese Grand Prix,Manor Marussia,Will Stevens,Alexander Rossi,24,12,19,18,0.0,0.0,0,1,1
2015,14,Japanese Grand Prix,McLaren,Fernando Alonso,Jenson Button,34,247,11,16,0.0,0.0,1,1,1
2015,14,Japanese Grand Prix,McLaren,Jenson Button,Fernando Alonso,35,277,16,11,0.0,0.0,0,0,0
2015,14,Japanese Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,30,161,1,2,25.0,18.0,1,0,1
2015,14,Japanese Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,30,179,2,1,18.0,25.0,0,1,1
2015,14,Japanese Grand Prix,Red Bull,Daniel Ricciardo,Daniil Kvyat,26,82,15,13,0.0,0.0,0,1,0
2015,14,Japanese Grand Prix,Red Bull,Daniil Kvyat,Daniel Ricciardo,21,31,13,15,0.0,0.0,1,0,1
2015,14,Japanese Grand Prix,Sauber,Felipe Nasr,Marcus Ericsson,23,12,,,,,,0,
2015,14,Japanese Grand Prix,Sauber,Marcus Ericsson,Felipe Nasr,25,29,,,,,,1,
2015,14,Japanese Grand Prix,Toro Rosso,Carlos Sainz,Max Verstappen,21,13,10,9,1.0,2.0,0,1,1
2015,14,Japanese Grand Prix,Toro Rosso,Max Verstappen,Carlos Sainz,17,13,9,10,2.0,1.0,1,0,1
2015,14,Japanese Grand Prix,Williams,Felipe Massa,Valtteri Bottas,34,223,17,5,0.0,10.0,0,0,0
2015,14,Japanese Grand Prix,Williams,Valtteri Bottas,Felipe Massa,26,50,5,17,10.0,0.0,1,1,1
2015,15,Russian Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,35,226,8,2,4.0,18.0,0,0,0
2015,15,Russian Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,28,153,2,8,18.0,4.0,1,1,1
2015,15,Russian Grand Prix,Force India,Nico Hülkenberg,Sergio Pérez,28,89,,,,,,1,
2015,15,Russian Grand Prix,Force India,Sergio Pérez,Nico Hülkenberg,25,88,,,,,,0,
2015,15,Russian Grand Prix,Lotus F1,Pastor Maldonado,Romain Grosjean,30,90,,,,,,0,
2015,15,Russian Grand Prix,Lotus F1,Romain Grosjean,Pastor Maldonado,29,78,,,,,,1,
2015,15,Russian Grand Prix,Manor Marussia,Roberto Merhi,Will Stevens,24,11,13,14,0.0,0.0,1,0,1
2015,15,Russian Grand Prix,Manor Marussia,Will Stevens,Roberto Merhi,24,13,14,13,0.0,0.0,0,1,1
2015,15,Russian Grand Prix,McLaren,Fernando Alonso,Jenson Button,34,248,11,9,0.0,2.0,0,0,0
2015,15,Russian Grand Prix,McLaren,Jenson Button,Fernando Alonso,35,278,9,11,2.0,0.0,1,1,1
2015,15,Russian Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,30,162,,,,,,0,
2015,15,Russian Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,30,180,,,,,,1,
2015,15,Russian Grand Prix,Red Bull,Daniel Ricciardo,Daniil Kvyat,26,83,,,,,,1,
2015,15,Russian Grand Prix,Red Bull,Daniil Kvyat,Daniel Ricciardo,21,32,,,,,,0,
2015,15,Russian Grand Prix,Sauber,Felipe Nasr,Marcus Ericsson,23,13,,,,,,1,
2015,15,Russian Grand Prix,Sauber,Marcus Ericsson,Felipe Nasr,25,30,,,,,,0,
2015,15,Russian Grand Prix,Williams,Felipe Massa,Valtteri Bottas,34,224,,,,,,0,
2015,15,Russian Grand Prix,Williams,Valtteri Bottas,Felipe Massa,26,51,,,,,,1,
2015,16,United States Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,36,227,,,,,,0,
2015,16,United States Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,28,154,,,,,,1,
2015,16,United States Grand Prix,Force India,Nico Hülkenberg,Sergio Pérez,28,90,,,,,,0,
2015,16,United States Grand Prix,Force India,Sergio Pérez,Nico Hülkenberg,25,89,,,,,,1,
2015,16,United States Grand Prix,Lotus F1,Pastor Maldonado,Romain Grosjean,30,91,,,,,,0,
2015,16,United States Grand Prix,Lotus F1,Romain Grosjean,Pastor Maldonado,29,79,,,,,,1,
2015,16,United States Grand Prix,Manor Marussia,Alexander Rossi,Will Stevens,24,2,,,,,,1,
2015,16,United States Grand Prix,Manor Marussia,Will Stevens,Alexander Rossi,24,14,,,,,,0,
2015,16,United States Grand Prix,McLaren,Fernando Alonso,Jenson Button,34,249,11,6,0.0,8.0,0,1,0
2015,16,United States Grand Prix,McLaren,Jenson Button,Fernando Alonso,35,279,6,11,8.0,0.0,1,0,1
2015,16,United States Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,30,163,1,2,25.0,18.0,1,0,1
2015,16,United States Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,30,181,2,1,18.0,25.0,0,1,1
2015,16,United States Grand Prix,Red Bull,Daniel Ricciardo,Daniil Kvyat,26,84,,,,,,1,
2015,16,United States Grand Prix,Red Bull,Daniil Kvyat,Daniel Ricciardo,21,33,,,,,,0,
2015,16,United States Grand Prix,Sauber,Felipe Nasr,Marcus Ericsson,23,14,,,,,,0,
2015,16,United States Grand Prix,Sauber,Marcus Ericsson,Felipe Nasr,25,31,,,,,,1,
2015,16,United States Grand Prix,Toro Rosso,Carlos Sainz,Max Verstappen,21,15,7,4,6.0,12.0,0,0,0
2015,16,United States Grand Prix,Toro Rosso,Max Verstappen,Carlos Sainz,18,15,4,7,12.0,6.0,1,1,1
2015,16,United States Grand Prix,Williams,Felipe Massa,Valtteri Bottas,34,225,,,,,,1,
2015,16,United States Grand Prix,Williams,Valtteri Bottas,Felipe Massa,26,52,,,,,,0,
2015,17,Mexican Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,36,228,,,,,,0,
2015,17,Mexican Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,28,155,,,,,,1,
2015,17,Mexican Grand Prix,Force India,Nico Hülkenberg,Sergio Pérez,28,91,7,8,6.0,4.0,1,0,1
2015,17,Mexican Grand Prix,Force India,Sergio Pérez,Nico Hülkenberg,25,90,8,7,4.0,6.0,0,1,1
2015,17,Mexican Grand Prix,Lotus F1,Pastor Maldonado,Romain Grosjean,30,92,11,10,0.0,1.0,0,0,1
2015,17,Mexican Grand Prix,Lotus F1,Romain Grosjean,Pastor Maldonado,29,80,10,11,1.0,0.0,1,1,1
2015,17,Mexican Grand Prix,Manor Marussia,Alexander Rossi,Will Stevens,24,3,15,16,0.0,0.0,1,1,1
2015,17,Mexican Grand Prix,Manor Marussia,Will Stevens,Alexander Rossi,24,15,16,15,0.0,0.0,0,0,1
2015,17,Mexican Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,30,164,2,1,18.0,25.0,0,0,1
2015,17,Mexican Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,30,182,1,2,25.0,18.0,1,1,1
2015,17,Mexican Grand Prix,Red Bull,Daniel Ricciardo,Daniil Kvyat,26,85,5,4,10.0,12.0,0,0,1
2015,17,Mexican Grand Prix,Red Bull,Daniil Kvyat,Daniel Ricciardo,21,34,4,5,12.0,10.0,1,1,1
2015,17,Mexican Grand Prix,Sauber,Felipe Nasr,Marcus Ericsson,23,15,,,,,,0,
2015,17,Mexican Grand Prix,Sauber,Marcus Ericsson,Felipe Nasr,25,32,,,,,,1,
2015,17,Mexican Grand Prix,Toro Rosso,Carlos Sainz,Max Verstappen,21,16,13,9,0.0,2.0,0,0,0
2015,17,Mexican Grand Prix,Toro Rosso,Max Verstappen,Carlos Sainz,18,16,9,13,2.0,0.0,1,1,1
2015,17,Mexican Grand Prix,Williams,Felipe Massa,Valtteri Bottas,34,226,6,3,8.0,15.0,0,0,0
2015,17,Mexican Grand Prix,Williams,Valtteri Bottas,Felipe Massa,26,53,3,6,15.0,8.0,1,1,1
2015,18,Brazilian Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,36,229,4,3,12.0,15.0,0,0,1
2015,18,Brazilian Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,28,156,3,4,15.0,12.0,1,1,1
2015,18,Brazilian Grand Prix,Force India,Nico Hülkenberg,Sergio Pérez,28,92,6,12,8.0,0.0,1,1,1
2015,18,Brazilian Grand Prix,Force India,Sergio Pérez,Nico Hülkenberg,25,91,12,6,0.0,8.0,0,0,0
2015,18,Brazilian Grand Prix,Lotus F1,Pastor Maldonado,Romain Grosjean,30,93,10,8,1.0,4.0,0,0,0
2015,18,Brazilian Grand Prix,Lotus F1,Romain Grosjean,Pastor Maldonado,29,81,8,10,4.0,1.0,1,1,1
2015,18,Brazilian Grand Prix,Manor Marussia,Alexander Rossi,Will Stevens,24,4,18,17,0.0,0.0,0,1,1
2015,18,Brazilian Grand Prix,Manor Marussia,Will Stevens,Alexander Rossi,24,16,17,18,0.0,0.0,1,0,1
2015,18,Brazilian Grand Prix,McLaren,Fernando Alonso,Jenson Button,34,251,15,14,0.0,0.0,0,,1
2015,18,Brazilian Grand Prix,McLaren,Jenson Button,Fernando Alonso,35,281,14,15,0.0,0.0,1,,1
2015,18,Brazilian Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,30,165,2,1,18.0,25.0,0,0,1
2015,18,Brazilian Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,30,183,1,2,25.0,18.0,1,1,1
2015,18,Brazilian Grand Prix,Red Bull,Daniel Ricciardo,Daniil Kvyat,26,86,11,7,0.0,6.0,0,0,0
2015,18,Brazilian Grand Prix,Red Bull,Daniil Kvyat,Daniel Ricciardo,21,35,7,11,6.0,0.0,1,1,1
2015,18,Brazilian Grand Prix,Sauber,Felipe Nasr,Marcus Ericsson,23,16,13,16,0.0,0.0,1,1,1
2015,18,Brazilian Grand Prix,Sauber,Marcus Ericsson,Felipe Nasr,25,33,16,13,0.0,0.0,0,0,0
2015,18,Brazilian Grand Prix,Toro Rosso,Carlos Sainz,Max Verstappen,21,17,,,,,,0,
2015,18,Brazilian Grand Prix,Toro Rosso,Max Verstappen,Carlos Sainz,18,17,,,,,,1,
2015,18,Brazilian Grand Prix,Williams,Felipe Massa,Valtteri Bottas,34,227,,,,,,0,
2015,18,Brazilian Grand Prix,Williams,Valtteri Bottas,Felipe Massa,26,54,,,,,,1,
2015,19,Abu Dhabi Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,36,230,3,4,15.0,12.0,1,1,1
2015,19,Abu Dhabi Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,28,157,4,3,12.0,15.0,0,0,1
2015,19,Abu Dhabi Grand Prix,Force India,Nico Hülkenberg,Sergio Pérez,28,93,7,5,6.0,10.0,0,0,0
2015,19,Abu Dhabi Grand Prix,Force India,Sergio Pérez,Nico Hülkenberg,25,92,5,7,10.0,6.0,1,1,1
2015,19,Abu Dhabi Grand Prix,Lotus F1,Pastor Maldonado,Romain Grosjean,30,94,,,,,,1,
2015,19,Abu Dhabi Grand Prix,Lotus F1,Romain Grosjean,Pastor Maldonado,29,82,,,,,,0,
2015,19,Abu Dhabi Grand Prix,Manor Marussia,Roberto Merhi,Will Stevens,24,12,19,18,0.0,0.0,0,0,1
2015,19,Abu Dhabi Grand Prix,Manor Marussia,Will Stevens,Roberto Merhi,24,17,18,19,0.0,0.0,1,1,1
2015,19,Abu Dhabi Grand Prix,McLaren,Fernando Alonso,Jenson Button,34,252,17,12,0.0,0.0,0,0,0
2015,19,Abu Dhabi Grand Prix,McLaren,Jenson Button,Fernando Alonso,35,282,12,17,0.0,0.0,1,1,1
2015,19,Abu Dhabi Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,30,166,2,1,18.0,25.0,0,0,1
2015,19,Abu Dhabi Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,30,184,1,2,25.0,18.0,1,1,1
2015,19,Abu Dhabi Grand Prix,Red Bull,Daniel Ricciardo,Daniil Kvyat,26,87,6,10,8.0,1.0,1,1,1
2015,19,Abu Dhabi Grand Prix,Red Bull,Daniil Kvyat,Daniel Ricciardo,21,36,10,6,1.0,8.0,0,0,0
2015,19,Abu Dhabi Grand Prix,Sauber,Felipe Nasr,Marcus Ericsson,23,17,15,14,0.0,0.0,0,1,1
2015,19,Abu Dhabi Grand Prix,Sauber,Marcus Ericsson,Felipe Nasr,25,34,14,15,0.0,0.0,1,0,1
2015,19,Abu Dhabi Grand Prix,Toro Rosso,Carlos Sainz,Max Verstappen,21,18,11,16,0.0,0.0,1,1,1
2015,19,Abu Dhabi Grand Prix,Toro Rosso,Max Verstappen,Carlos Sainz,18,18,16,11,0.0,0.0,0,0,0
2015,19,Abu Dhabi Grand Prix,Williams,Felipe Massa,Valtteri Bottas,34,228,8,13,4.0,0.0,1,0,1
2015,19,Abu Dhabi Grand Prix,Williams,Valtteri Bottas,Felipe Massa,26,55,13,8,0.0,4.0,0,1,0
2016,1,Australian Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,36,231,,,,,,0,
2016,1,Australian Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,28,158,,,,,,1,
2016,1,Australian Grand Prix,Force India,Nico Hülkenberg,Sergio Pérez,28,94,7,13,6.0,0.0,1,0,1
2016,1,Australian Grand Prix,Force India,Sergio Pérez,Nico Hülkenberg,26,93,13,7,0.0,6.0,0,1,0
2016,1,Australian Grand Prix,Haas F1 Team,Esteban Gutiérrez,Romain Grosjean,24,38,,,,,,0,
2016,1,Australian Grand Prix,Haas F1 Team,Romain Grosjean,Esteban Gutiérrez,29,83,,,,,,1,
2016,1,Australian Grand Prix,Manor Marussia,Pascal Wehrlein,Rio Haryanto,21,0,,,,,,0,
2016,1,Australian Grand Prix,Manor Marussia,Rio Haryanto,Pascal Wehrlein,23,0,,,,,,1,
2016,1,Australian Grand Prix,McLaren,Fernando Alonso,Jenson Button,34,253,,,,,,1,
2016,1,Australian Grand Prix,McLaren,Jenson Button,Fernando Alonso,36,283,,,,,,0,
2016,1,Australian Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,31,167,2,1,18.0,25.0,0,1,1
2016,1,Australian Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,30,185,1,2,25.0,18.0,1,0,1
2016,1,Australian Grand Prix,Red Bull,Daniel Ricciardo,Daniil Kvyat,26,88,,,,,,1,
2016,1,Australian Grand Prix,Red Bull,Daniil Kvyat,Daniel Ricciardo,21,37,,,,,,0,
2016,1,Australian Grand Prix,Renault,Jolyon Palmer,Kevin Magnussen,25,0,11,12,0.0,0.0,1,1,1
2016,1,Australian Grand Prix,Renault,Kevin Magnussen,Jolyon Palmer,23,19,12,11,0.0,0.0,0,0,1
2016,1,Australian Grand Prix,Sauber,Felipe Nasr,Marcus Ericsson,23,18,,,,,,0,
2016,1,Australian Grand Prix,Sauber,Marcus Ericsson,Felipe Nasr,25,35,,,,,,1,
2016,1,Australian Grand Prix,Toro Rosso,Carlos Sainz,Max Verstappen,21,19,9,10,2.0,1.0,1,0,1
2016,1,Australian Grand Prix,Toro Rosso,Max Verstappen,Carlos Sainz,18,19,10,9,1.0,2.0,0,1,1
2016,1,Australian Grand Prix,Williams,Felipe Massa,Valtteri Bottas,34,229,5,8,10.0,4.0,1,1,1
2016,1,Australian Grand Prix,Williams,Valtteri Bottas,Felipe Massa,26,56,8,5,4.0,10.0,0,0,0
2016,2,Bahrain Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,36,232,,,,,,0,
2016,2,Bahrain Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,28,159,,,,,,1,
2016,2,Bahrain Grand Prix,Force India,Nico Hülkenberg,Sergio Pérez,28,95,15,16,0.0,0.0,1,1,1
2016,2,Bahrain Grand Prix,Force India,Sergio Pérez,Nico Hülkenberg,26,94,16,15,0.0,0.0,0,0,1
2016,2,Bahrain Grand Prix,Haas F1 Team,Esteban Gutiérrez,Romain Grosjean,24,39,,,,,,0,
2016,2,Bahrain Grand Prix,Haas F1 Team,Romain Grosjean,Esteban Gutiérrez,29,84,,,,,,1,
2016,2,Bahrain Grand Prix,Manor Marussia,Pascal Wehrlein,Rio Haryanto,21,1,13,17,0.0,0.0,1,1,1
2016,2,Bahrain Grand Prix,Manor Marussia,Rio Haryanto,Pascal Wehrlein,23,1,17,13,0.0,0.0,0,0,0
2016,2,Bahrain Grand Prix,McLaren,Jenson Button,Stoffel Vandoorne,36,284,,,,,,0,
2016,2,Bahrain Grand Prix,McLaren,Stoffel Vandoorne,Jenson Button,24,0,,,,,,1,
2016,2,Bahrain Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,31,168,3,1,15.0,25.0,0,1,0
2016,2,Bahrain Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,30,186,1,3,25.0,15.0,1,0,1
2016,2,Bahrain Grand Prix,Red Bull,Daniel Ricciardo,Daniil Kvyat,26,89,4,7,12.0,6.0,1,1,1
2016,2,Bahrain Grand Prix,Red Bull,Daniil Kvyat,Daniel Ricciardo,21,37,7,4,6.0,12.0,0,0,0
2016,2,Bahrain Grand Prix,Renault,Jolyon Palmer,Kevin Magnussen,25,1,,,,,,0,
2016,2,Bahrain Grand Prix,Renault,Kevin Magnussen,Jolyon Palmer,23,20,,,,,,1,
2016,2,Bahrain Grand Prix,Sauber,Felipe Nasr,Marcus Ericsson,23,19,14,12,0.0,0.0,0,0,0
2016,2,Bahrain Grand Prix,Sauber,Marcus Ericsson,Felipe Nasr,25,36,12,14,0.0,0.0,1,1,1
2016,2,Bahrain Grand Prix,Toro Rosso,Carlos Sainz,Max Verstappen,21,20,,,,,,0,
2016,2,Bahrain Grand Prix,Toro Rosso,Max Verstappen,Carlos Sainz,18,20,,,,,,1,
2016,2,Bahrain Grand Prix,Williams,Felipe Massa,Valtteri Bottas,34,230,8,9,4.0,2.0,1,0,1
2016,2,Bahrain Grand Prix,Williams,Valtteri Bottas,Felipe Massa,26,57,9,8,2.0,4.0,0,1,1
2016,3,Chinese Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,36,233,5,2,10.0,18.0,0,1,0
2016,3,Chinese Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,28,159,2,5,18.0,10.0,1,0,1
2016,3,Chinese Grand Prix,Force India,Nico Hülkenberg,Sergio Pérez,28,96,15,11,0.0,0.0,0,0,0
2016,3,Chinese Grand Prix,Force India,Sergio Pérez,Nico Hülkenberg,26,95,11,15,0.0,0.0,1,1,1
2016,3,Chinese Grand Prix,Haas F1 Team,Esteban Gutiérrez,Romain Grosjean,24,40,14,19,0.0,0.0,1,0,1
2016,3,Chinese Grand Prix,Haas F1 Team,Romain Grosjean,Esteban Gutiérrez,30,85,19,14,0.0,0.0,0,1,0
2016,3,Chinese Grand Prix,Manor Marussia,Pascal Wehrlein,Rio Haryanto,21,2,18,21,0.0,0.0,1,,1
2016,3,Chinese Grand Prix,Manor Marussia,Rio Haryanto,Pascal Wehrlein,23,2,21,18,0.0,0.0,0,,0
2016,3,Chinese Grand Prix,McLaren,Fernando Alonso,Jenson Button,34,254,12,13,0.0,0.0,1,1,1
2016,3,Chinese Grand Prix,McLaren,Jenson Button,Fernando Alonso,36,285,13,12,0.0,0.0,0,0,1
2016,3,Chinese Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,31,169,7,1,6.0,25.0,0,,0
2016,3,Chinese Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,30,187,1,7,25.0,6.0,1,,1
2016,3,Chinese Grand Prix,Red Bull,Daniel Ricciardo,Daniil Kvyat,26,90,4,3,12.0,15.0,0,1,1
2016,3,Chinese Grand Prix,Red Bull,Daniil Kvyat,Daniel Ricciardo,21,38,3,4,15.0,12.0,1,0,1
2016,3,Chinese Grand Prix,Renault,Jolyon Palmer,Kevin Magnussen,25,1,22,17,0.0,0.0,0,0,0
2016,3,Chinese Grand Prix,Renault,Kevin Magnussen,Jolyon Palmer,23,21,17,22,0.0,0.0,1,1,1
2016,3,Chinese Grand Prix,Sauber,Felipe Nasr,Marcus Ericsson,23,20,20,16,0.0,0.0,0,0,0
2016,3,Chinese Grand Prix,Sauber,Marcus Ericsson,Felipe Nasr,25,37,16,20,0.0,0.0,1,1,1
2016,3,Chinese Grand Prix,Toro Rosso,Carlos Sainz,Max Verstappen,21,21,9,8,2.0,4.0,0,1,1
2016,3,Chinese Grand Prix,Toro Rosso,Max Verstappen,Carlos Sainz,18,21,8,9,4.0,2.0,1,0,1
2016,3,Chinese Grand Prix,Williams,Felipe Massa,Valtteri Bottas,34,231,6,10,8.0,1.0,1,0,1
2016,3,Chinese Grand Prix,Williams,Valtteri Bottas,Felipe Massa,26,58,10,6,1.0,8.0,0,1,0
2016,4,Russian Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,36,234,,,,,,0,
2016,4,Russian Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,28,160,,,,,,1,
2016,4,Russian Grand Prix,Force India,Nico Hülkenberg,Sergio Pérez,28,97,,,,,,0,
2016,4,Russian Grand Prix,Force India,Sergio Pérez,Nico Hülkenberg,26,96,,,,,,1,
2016,4,Russian Grand Prix,Haas F1 Team,Esteban Gutiérrez,Romain Grosjean,24,41,17,8,0.0,4.0,0,0,0
2016,4,Russian Grand Prix,Haas F1 Team,Romain Grosjean,Esteban Gutiérrez,30,86,8,17,4.0,0.0,1,1,1
2016,4,Russian Grand Prix,Manor Marussia,Pascal Wehrlein,Rio Haryanto,21,3,,,,,,1,
2016,4,Russian Grand Prix,Manor Marussia,Rio Haryanto,Pascal Wehrlein,23,3,,,,,,0,
2016,4,Russian Grand Prix,McLaren,Fernando Alonso,Jenson Button,34,255,6,10,8.0,1.0,1,0,1
2016,4,Russian Grand Prix,McLaren,Jenson Button,Fernando Alonso,36,286,10,6,1.0,8.0,0,1,0
2016,4,Russian Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,31,170,2,1,18.0,25.0,0,0,1
2016,4,Russian Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,30,188,1,2,25.0,18.0,1,1,1
2016,4,Russian Grand Prix,Red Bull,Daniel Ricciardo,Daniil Kvyat,26,91,11,15,0.0,0.0,1,1,1
2016,4,Russian Grand Prix,Red Bull,Daniil Kvyat,Daniel Ricciardo,22,39,15,11,0.0,0.0,0,0,0
2016,4,Russian Grand Prix,Renault,Jolyon Palmer,Kevin Magnussen,25,2,13,7,0.0,6.0,0,0,0
2016,4,Russian Grand Prix,Renault,Kevin Magnussen,Jolyon Palmer,23,22,7,13,6.0,0.0,1,1,1
2016,4,Russian Grand Prix,Sauber,Felipe Nasr,Marcus Ericsson,23,21,16,14,0.0,0.0,0,1,0
2016,4,Russian Grand Prix,Sauber,Marcus Ericsson,Felipe Nasr,25,38,14,16,0.0,0.0,1,0,1
2016,4,Russian Grand Prix,Toro Rosso,Carlos Sainz,Max Verstappen,21,22,,,,,,0,
2016,4,Russian Grand Prix,Toro Rosso,Max Verstappen,Carlos Sainz,18,22,,,,,,1,
2016,4,Russian Grand Prix,Williams,Felipe Massa,Valtteri Bottas,35,232,5,4,10.0,12.0,0,0,1
2016,4,Russian Grand Prix,Williams,Valtteri Bottas,Felipe Massa,26,59,4,5,12.0,10.0,1,1,1
2016,5,Spanish Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,36,235,2,3,18.0,15.0,1,1,1
2016,5,Spanish Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,28,161,3,2,15.0,18.0,0,0,1
2016,5,Spanish Grand Prix,Force India,Nico Hülkenberg,Sergio Pérez,28,98,,,,,,0,
2016,5,Spanish Grand Prix,Force India,Sergio Pérez,Nico Hülkenberg,26,97,,,,,,1,
2016,5,Spanish Grand Prix,Haas F1 Team,Esteban Gutiérrez,Romain Grosjean,24,42,,,,,,0,
2016,5,Spanish Grand Prix,Haas F1 Team,Romain Grosjean,Esteban Gutiérrez,30,87,,,,,,1,
2016,5,Spanish Grand Prix,Manor Marussia,Pascal Wehrlein,Rio Haryanto,21,4,16,17,0.0,0.0,1,1,1
2016,5,Spanish Grand Prix,Manor Marussia,Rio Haryanto,Pascal Wehrlein,23,4,17,16,0.0,0.0,0,0,1
2016,5,Spanish Grand Prix,McLaren,Fernando Alonso,Jenson Button,34,256,,,,,,1,
2016,5,Spanish Grand Prix,McLaren,Jenson Button,Fernando Alonso,36,287,,,,,,0,
2016,5,Spanish Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,31,171,,,,,,1,
2016,5,Spanish Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,30,189,,,,,,0,
2016,5,Spanish Grand Prix,Red Bull,Daniel Ricciardo,Max Verstappen,26,92,4,1,12.0,25.0,0,1,0
2016,5,Spanish Grand Prix,Red Bull,Max Verstappen,Daniel Ricciardo,18,23,1,4,25.0,12.0,1,0,1
2016,5,Spanish Grand Prix,Renault,Jolyon Palmer,Kevin Magnussen,25,3,13,14,0.0,0.0,1,0,1
2016,5,Spanish Grand Prix,Renault,Kevin Magnussen,Jolyon Palmer,23,23,14,13,0.0,0.0,0,1,1
2016,5,Spanish Grand Prix,Sauber,Felipe Nasr,Marcus Ericsson,23,22,15,12,0.0,0.0,0,0,0
2016,5,Spanish Grand Prix,Sauber,Marcus Ericsson,Felipe Nasr,25,39,12,15,0.0,0.0,1,1,1
2016,5,Spanish Grand Prix,Toro Rosso,Carlos Sainz,Daniil Kvyat,21,23,6,10,8.0,1.0,1,1,1
2016,5,Spanish Grand Prix,Toro Rosso,Daniil Kvyat,Carlos Sainz,22,40,10,6,1.0,8.0,0,0,0
2016,5,Spanish Grand Prix,Williams,Felipe Massa,Valtteri Bottas,35,233,8,5,4.0,10.0,0,0,0
2016,5,Spanish Grand Prix,Williams,Valtteri Bottas,Felipe Massa,26,60,5,8,10.0,4.0,1,1,1
2016,6,Monaco Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,36,236,,,,,,0,
2016,6,Monaco Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,28,162,,,,,,1,
2016,6,Monaco Grand Prix,Force India,Nico Hülkenberg,Sergio Pérez,28,99,6,3,8.0,15.0,0,1,0
2016,6,Monaco Grand Prix,Force India,Sergio Pérez,Nico Hülkenberg,26,98,3,6,15.0,8.0,1,0,1
2016,6,Monaco Grand Prix,Haas F1 Team,Esteban Gutiérrez,Romain Grosjean,24,43,11,13,0.0,0.0,1,1,1
2016,6,Monaco Grand Prix,Haas F1 Team,Romain Grosjean,Esteban Gutiérrez,30,88,13,11,0.0,0.0,0,0,0
2016,6,Monaco Grand Prix,Manor Marussia,Pascal Wehrlein,Rio Haryanto,21,5,14,15,0.0,0.0,1,0,1
2016,6,Monaco Grand Prix,Manor Marussia,Rio Haryanto,Pascal Wehrlein,23,5,15,14,0.0,0.0,0,1,1
2016,6,Monaco Grand Prix,McLaren,Fernando Alonso,Jenson Button,34,257,5,9,10.0,2.0,1,1,1
2016,6,Monaco Grand Prix,McLaren,Jenson Button,Fernando Alonso,36,288,9,5,2.0,10.0,0,0,0
2016,6,Monaco Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,31,172,1,7,25.0,6.0,1,0,1
2016,6,Monaco Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,30,190,7,1,6.0,25.0,0,1,0
2016,6,Monaco Grand Prix,Red Bull,Daniel Ricciardo,Max Verstappen,26,93,,,,,,1,
2016,6,Monaco Grand Prix,Red Bull,Max Verstappen,Daniel Ricciardo,18,24,,,,,,0,
2016,6,Monaco Grand Prix,Renault,Jolyon Palmer,Kevin Magnussen,25,4,,,,,,0,
2016,6,Monaco Grand Prix,Renault,Kevin Magnussen,Jolyon Palmer,23,24,,,,,,1,
2016,6,Monaco Grand Prix,Toro Rosso,Carlos Sainz,Daniil Kvyat,21,24,,,,,,1,
2016,6,Monaco Grand Prix,Toro Rosso,Daniil Kvyat,Carlos Sainz,22,41,,,,,,0,
2016,6,Monaco Grand Prix,Williams,Felipe Massa,Valtteri Bottas,35,234,10,12,1.0,0.0,1,0,1
2016,6,Monaco Grand Prix,Williams,Valtteri Bottas,Felipe Massa,26,61,12,10,0.0,1.0,0,1,0
2016,7,Canadian Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,36,237,6,2,8.0,18.0,0,0,0
2016,7,Canadian Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,28,163,2,6,18.0,8.0,1,1,1
2016,7,Canadian Grand Prix,Force India,Nico Hülkenberg,Sergio Pérez,28,100,8,10,4.0,1.0,1,1,1
2016,7,Canadian Grand Prix,Force India,Sergio Pérez,Nico Hülkenberg,26,99,10,8,1.0,4.0,0,0,0
2016,7,Canadian Grand Prix,Haas F1 Team,Esteban Gutiérrez,Romain Grosjean,24,44,13,14,0.0,0.0,1,1,1
2016,7,Canadian Grand Prix,Haas F1 Team,Romain Grosjean,Esteban Gutiérrez,30,89,14,13,0.0,0.0,0,0,1
2016,7,Canadian Grand Prix,Manor Marussia,Pascal Wehrlein,Rio Haryanto,21,6,17,19,0.0,0.0,1,1,1
2016,7,Canadian Grand Prix,Manor Marussia,Rio Haryanto,Pascal Wehrlein,23,6,19,17,0.0,0.0,0,0,0
2016,7,Canadian Grand Prix,McLaren,Fernando Alonso,Jenson Button,34,258,,,,,,1,
2016,7,Canadian Grand Prix,McLaren,Jenson Button,Fernando Alonso,36,289,,,,,,0,
2016,7,Canadian Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,31,173,1,5,25.0,10.0,1,1,1
2016,7,Canadian Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,30,191,5,1,10.0,25.0,0,0,0
2016,7,Canadian Grand Prix,Red Bull,Daniel Ricciardo,Max Verstappen,26,94,7,4,6.0,12.0,0,1,0
2016,7,Canadian Grand Prix,Red Bull,Max Verstappen,Daniel Ricciardo,18,25,4,7,12.0,6.0,1,0,1
2016,7,Canadian Grand Prix,Sauber,Felipe Nasr,Marcus Ericsson,23,24,18,15,0.0,0.0,0,0,0
2016,7,Canadian Grand Prix,Sauber,Marcus Ericsson,Felipe Nasr,25,41,15,18,0.0,0.0,1,1,1
2016,7,Canadian Grand Prix,Toro Rosso,Carlos Sainz,Daniil Kvyat,21,25,9,12,2.0,0.0,1,0,1
2016,7,Canadian Grand Prix,Toro Rosso,Daniil Kvyat,Carlos Sainz,22,42,12,9,0.0,2.0,0,1,0
2016,7,Canadian Grand Prix,Williams,Felipe Massa,Valtteri Bottas,35,235,,,,,,0,
2016,7,Canadian Grand Prix,Williams,Valtteri Bottas,Felipe Massa,26,62,,,,,,1,
2016,8,European Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,36,238,4,2,12.0,18.0,0,0,0
2016,8,European Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,28,164,2,4,18.0,12.0,1,1,1
2016,8,European Grand Prix,Force India,Nico Hülkenberg,Sergio Pérez,28,101,9,3,2.0,15.0,0,0,0
2016,8,European Grand Prix,Force India,Sergio Pérez,Nico Hülkenberg,26,100,3,9,15.0,2.0,1,1,1
2016,8,European Grand Prix,Haas F1 Team,Esteban Gutiérrez,Romain Grosjean,24,45,16,13,0.0,0.0,0,0,0
2016,8,European Grand Prix,Haas F1 Team,Romain Grosjean,Esteban Gutiérrez,30,90,13,16,0.0,0.0,1,1,1
2016,8,European Grand Prix,Manor Marussia,Pascal Wehrlein,Rio Haryanto,21,7,,,,,,0,
2016,8,European Grand Prix,Manor Marussia,Rio Haryanto,Pascal Wehrlein,23,7,,,,,,1,
2016,8,European Grand Prix,McLaren,Fernando Alonso,Jenson Button,34,259,,,,,,1,
2016,8,European Grand Prix,McLaren,Jenson Button,Fernando Alonso,36,290,,,,,,0,
2016,8,European Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,31,174,5,1,10.0,25.0,0,0,0
2016,8,European Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,30,192,1,5,25.0,10.0,1,1,1
2016,8,European Grand Prix,Red Bull,Daniel Ricciardo,Max Verstappen,26,95,7,8,6.0,4.0,1,1,1
2016,8,European Grand Prix,Red Bull,Max Verstappen,Daniel Ricciardo,18,26,8,7,4.0,6.0,0,0,1
2016,8,European Grand Prix,Renault,Jolyon Palmer,Kevin Magnussen,25,6,15,14,0.0,0.0,0,0,1
2016,8,European Grand Prix,Renault,Kevin Magnussen,Jolyon Palmer,23,26,14,15,0.0,0.0,1,1,1
2016,8,European Grand Prix,Sauber,Felipe Nasr,Marcus Ericsson,23,25,12,17,0.0,0.0,1,1,1
2016,8,European Grand Prix,Sauber,Marcus Ericsson,Felipe Nasr,25,42,17,12,0.0,0.0,0,0,0
2016,8,European Grand Prix,Toro Rosso,Carlos Sainz,Daniil Kvyat,21,26,,,,,,0,
2016,8,European Grand Prix,Toro Rosso,Daniil Kvyat,Carlos Sainz,22,43,,,,,,1,
2016,8,European Grand Prix,Williams,Felipe Massa,Valtteri Bottas,35,236,10,6,1.0,8.0,0,1,0
2016,8,European Grand Prix,Williams,Valtteri Bottas,Felipe Massa,26,63,6,10,8.0,1.0,1,0,1
2016,9,Austrian Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,36,239,,,,,,0,
2016,9,Austrian Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,29,165,,,,,,1,
2016,9,Austrian Grand Prix,Force India,Nico Hülkenberg,Sergio Pérez,28,102,,,,,,1,
2016,9,Austrian Grand Prix,Force India,Sergio Pérez,Nico Hülkenberg,26,101,,,,,,0,
2016,9,Austrian Grand Prix,Haas F1 Team,Esteban Gutiérrez,Romain Grosjean,24,46,11,7,0.0,6.0,0,1,0
2016,9,Austrian Grand Prix,Haas F1 Team,Romain Grosjean,Esteban Gutiérrez,30,91,7,11,6.0,0.0,1,0,1
2016,9,Austrian Grand Prix,Manor Marussia,Pascal Wehrlein,Rio Haryanto,21,8,10,16,1.0,0.0,1,1,1
2016,9,Austrian Grand Prix,Manor Marussia,Rio Haryanto,Pascal Wehrlein,23,8,16,10,0.0,1.0,0,0,0
2016,9,Austrian Grand Prix,McLaren,Fernando Alonso,Jenson Button,34,260,,,,,,0,
2016,9,Austrian Grand Prix,McLaren,Jenson Button,Fernando Alonso,36,291,,,,,,1,
2016,9,Austrian Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,31,175,1,4,25.0,12.0,1,1,1
2016,9,Austrian Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,31,193,4,1,12.0,25.0,0,0,0
2016,9,Austrian Grand Prix,Red Bull,Daniel Ricciardo,Max Verstappen,27,96,5,2,10.0,18.0,0,1,0
2016,9,Austrian Grand Prix,Red Bull,Max Verstappen,Daniel Ricciardo,18,27,2,5,18.0,10.0,1,0,1
2016,9,Austrian Grand Prix,Renault,Jolyon Palmer,Kevin Magnussen,25,7,12,14,0.0,0.0,1,0,1
2016,9,Austrian Grand Prix,Renault,Kevin Magnussen,Jolyon Palmer,23,27,14,12,0.0,0.0,0,1,0
2016,9,Austrian Grand Prix,Sauber,Felipe Nasr,Marcus Ericsson,23,26,13,15,0.0,0.0,1,0,1
2016,9,Austrian Grand Prix,Sauber,Marcus Ericsson,Felipe Nasr,25,43,15,13,0.0,0.0,0,1,0
2016,9,Austrian Grand Prix,Toro Rosso,Carlos Sainz,Daniil Kvyat,21,27,,,,,,1,
2016,9,Austrian Grand Prix,Toro Rosso,Daniil Kvyat,Carlos Sainz,22,44,,,,,,0,
2016,9,Austrian Grand Prix,Williams,Felipe Massa,Valtteri Bottas,35,237,,,,,,0,
2016,9,Austrian Grand Prix,Williams,Valtteri Bottas,Felipe Massa,26,64,,,,,,1,
2016,10,British Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,36,240,5,9,10.0,2.0,1,1,1
2016,10,British Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,29,166,9,5,2.0,10.0,0,0,0
2016,10,British Grand Prix,Force India,Nico Hülkenberg,Sergio Pérez,28,103,7,6,6.0,8.0,0,1,1
2016,10,British Grand Prix,Force India,Sergio Pérez,Nico Hülkenberg,26,102,6,7,8.0,6.0,1,0,1
2016,10,British Grand Prix,Haas F1 Team,Esteban Gutiérrez,Romain Grosjean,24,47,,,,,,0,
2016,10,British Grand Prix,Haas F1 Team,Romain Grosjean,Esteban Gutiérrez,30,92,,,,,,1,
2016,10,British Grand Prix,Manor Marussia,Pascal Wehrlein,Rio Haryanto,21,9,,,,,,0,
2016,10,British Grand Prix,Manor Marussia,Rio Haryanto,Pascal Wehrlein,23,9,,,,,,1,
2016,10,British Grand Prix,McLaren,Fernando Alonso,Jenson Button,34,261,13,12,0.0,0.0,0,1,1
2016,10,British Grand Prix,McLaren,Jenson Button,Fernando Alonso,36,292,12,13,0.0,0.0,1,0,1
2016,10,British Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,31,176,1,3,25.0,15.0,1,1,1
2016,10,British Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,31,194,3,1,15.0,25.0,0,0,0
2016,10,British Grand Prix,Red Bull,Daniel Ricciardo,Max Verstappen,27,97,4,2,12.0,18.0,0,0,0
2016,10,British Grand Prix,Red Bull,Max Verstappen,Daniel Ricciardo,18,28,2,4,18.0,12.0,1,1,1
2016,10,British Grand Prix,Renault,Jolyon Palmer,Kevin Magnussen,25,8,,,,,,0,
2016,10,British Grand Prix,Renault,Kevin Magnussen,Jolyon Palmer,23,28,,,,,,1,
2016,10,British Grand Prix,Toro Rosso,Carlos Sainz,Daniil Kvyat,21,28,8,10,4.0,1.0,1,1,1
2016,10,British Grand Prix,Toro Rosso,Daniil Kvyat,Carlos Sainz,22,45,10,8,1.0,4.0,0,0,0
2016,10,British Grand Prix,Williams,Felipe Massa,Valtteri Bottas,35,238,11,14,0.0,0.0,1,0,1
2016,10,British Grand Prix,Williams,Valtteri Bottas,Felipe Massa,26,65,14,11,0.0,0.0,0,1,0
2016,11,Hungarian Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,36,241,6,4,8.0,12.0,0,0,0
2016,11,Hungarian Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,29,167,4,6,12.0,8.0,1,1,1
2016,11,Hungarian Grand Prix,Force India,Nico Hülkenberg,Sergio Pérez,28,104,10,11,1.0,0.0,1,1,1
2016,11,Hungarian Grand Prix,Force India,Sergio Pérez,Nico Hülkenberg,26,103,11,10,0.0,1.0,0,0,1
2016,11,Hungarian Grand Prix,Haas F1 Team,Esteban Gutiérrez,Romain Grosjean,24,48,13,14,0.0,0.0,1,0,1
2016,11,Hungarian Grand Prix,Haas F1 Team,Romain Grosjean,Esteban Gutiérrez,30,93,14,13,0.0,0.0,0,1,1
2016,11,Hungarian Grand Prix,Manor Marussia,Pascal Wehrlein,Rio Haryanto,21,10,19,21,0.0,0.0,1,1,1
2016,11,Hungarian Grand Prix,Manor Marussia,Rio Haryanto,Pascal Wehrlein,23,10,21,19,0.0,0.0,0,0,0
2016,11,Hungarian Grand Prix,McLaren,Fernando Alonso,Jenson Button,34,262,,,,,,1,
2016,11,Hungarian Grand Prix,McLaren,Jenson Button,Fernando Alonso,36,293,,,,,,0,
2016,11,Hungarian Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,31,177,1,2,25.0,18.0,1,0,1
2016,11,Hungarian Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,31,195,2,1,18.0,25.0,0,1,1
2016,11,Hungarian Grand Prix,Red Bull,Daniel Ricciardo,Max Verstappen,27,98,3,5,15.0,10.0,1,1,1
2016,11,Hungarian Grand Prix,Red Bull,Max Verstappen,Daniel Ricciardo,18,29,5,3,10.0,15.0,0,0,0
2016,11,Hungarian Grand Prix,Renault,Jolyon Palmer,Kevin Magnussen,25,9,12,15,0.0,0.0,1,1,1
2016,11,Hungarian Grand Prix,Renault,Kevin Magnussen,Jolyon Palmer,23,29,15,12,0.0,0.0,0,0,0
2016,11,Hungarian Grand Prix,Sauber,Felipe Nasr,Marcus Ericsson,23,28,17,20,0.0,0.0,1,1,1
2016,11,Hungarian Grand Prix,Sauber,Marcus Ericsson,Felipe Nasr,25,45,20,17,0.0,0.0,0,0,0
2016,11,Hungarian Grand Prix,Toro Rosso,Carlos Sainz,Daniil Kvyat,21,29,8,16,4.0,0.0,1,1,1
2016,11,Hungarian Grand Prix,Toro Rosso,Daniil Kvyat,Carlos Sainz,22,46,16,8,0.0,4.0,0,0,0
2016,11,Hungarian Grand Prix,Williams,Felipe Massa,Valtteri Bottas,35,239,18,9,0.0,2.0,0,0,0
2016,11,Hungarian Grand Prix,Williams,Valtteri Bottas,Felipe Massa,26,66,9,18,2.0,0.0,1,1,1
2016,12,German Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,36,242,6,5,8.0,10.0,0,1,1
2016,12,German Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,29,168,5,6,10.0,8.0,1,0,1
2016,12,German Grand Prix,Force India,Nico Hülkenberg,Sergio Pérez,28,105,7,10,6.0,1.0,1,1,1
2016,12,German Grand Prix,Force India,Sergio Pérez,Nico Hülkenberg,26,104,10,7,1.0,6.0,0,0,0
2016,12,German Grand Prix,Haas F1 Team,Esteban Gutiérrez,Romain Grosjean,24,49,11,13,0.0,0.0,1,1,1
2016,12,German Grand Prix,Haas F1 Team,Romain Grosjean,Esteban Gutiérrez,30,94,13,11,0.0,0.0,0,0,0
2016,12,German Grand Prix,Manor Marussia,Pascal Wehrlein,Rio Haryanto,21,11,17,20,0.0,0.0,1,1,1
2016,12,German Grand Prix,Manor Marussia,Rio Haryanto,Pascal Wehrlein,23,11,20,17,0.0,0.0,0,0,0
2016,12,German Grand Prix,McLaren,Fernando Alonso,Jenson Button,35,263,12,8,0.0,4.0,0,0,0
2016,12,German Grand Prix,McLaren,Jenson Button,Fernando Alonso,36,294,8,12,4.0,0.0,1,1,1
2016,12,German Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,31,178,1,4,25.0,12.0,1,0,1
2016,12,German Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,31,196,4,1,12.0,25.0,0,1,0
2016,12,German Grand Prix,Red Bull,Daniel Ricciardo,Max Verstappen,27,99,2,3,18.0,15.0,1,1,1
2016,12,German Grand Prix,Red Bull,Max Verstappen,Daniel Ricciardo,18,30,3,2,15.0,18.0,0,0,1
2016,12,German Grand Prix,Renault,Jolyon Palmer,Kevin Magnussen,25,10,19,16,0.0,0.0,0,1,0
2016,12,German Grand Prix,Renault,Kevin Magnussen,Jolyon Palmer,23,30,16,19,0.0,0.0,1,0,1
2016,12,German Grand Prix,Sauber,Felipe Nasr,Marcus Ericsson,23,29,,,,,,1,
2016,12,German Grand Prix,Sauber,Marcus Ericsson,Felipe Nasr,25,46,,,,,,0,
2016,12,German Grand Prix,Toro Rosso,Carlos Sainz,Daniil Kvyat,21,30,14,15,0.0,0.0,1,1,1
2016,12,German Grand Prix,Toro Rosso,Daniil Kvyat,Carlos Sainz,22,47,15,14,0.0,0.0,0,0,1
2016,12,German Grand Prix,Williams,Felipe Massa,Valtteri Bottas,35,240,,,,,,0,
2016,12,German Grand Prix,Williams,Valtteri Bottas,Felipe Massa,26,67,,,,,,1,
2016,13,Belgian Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,36,243,9,6,2.0,8.0,0,1,0
2016,13,Belgian Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,29,169,6,9,8.0,2.0,1,0,1
2016,13,Belgian Grand Prix,Force India,Nico Hülkenberg,Sergio Pérez,29,106,4,5,12.0,10.0,1,0,1
2016,13,Belgian Grand Prix,Force India,Sergio Pérez,Nico Hülkenberg,26,105,5,4,10.0,12.0,0,1,1
2016,13,Belgian Grand Prix,Haas F1 Team,Esteban Gutiérrez,Romain Grosjean,25,50,12,13,0.0,0.0,1,0,1
2016,13,Belgian Grand Prix,Haas F1 Team,Romain Grosjean,Esteban Gutiérrez,30,95,13,12,0.0,0.0,0,1,1
2016,13,Belgian Grand Prix,Manor Marussia,Esteban Ocon,Pascal Wehrlein,19,0,,,,,,0,
2016,13,Belgian Grand Prix,Manor Marussia,Pascal Wehrlein,Esteban Ocon,21,12,,,,,,1,
2016,13,Belgian Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,31,179,3,1,15.0,25.0,0,0,0
2016,13,Belgian Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,31,197,1,3,25.0,15.0,1,1,1
2016,13,Belgian Grand Prix,Red Bull,Daniel Ricciardo,Max Verstappen,27,100,2,11,18.0,0.0,1,0,1
2016,13,Belgian Grand Prix,Red Bull,Max Verstappen,Daniel Ricciardo,18,31,11,2,0.0,18.0,0,1,0
2016,13,Belgian Grand Prix,Renault,Jolyon Palmer,Kevin Magnussen,25,11,,,,,,0,
2016,13,Belgian Grand Prix,Renault,Kevin Magnussen,Jolyon Palmer,23,31,,,,,,1,
2016,13,Belgian Grand Prix,Sauber,Felipe Nasr,Marcus Ericsson,24,30,,,,,,1,
2016,13,Belgian Grand Prix,Sauber,Marcus Ericsson,Felipe Nasr,25,47,,,,,,0,
2016,13,Belgian Grand Prix,Toro Rosso,Carlos Sainz,Daniil Kvyat,21,31,,,,,,1,
2016,13,Belgian Grand Prix,Toro Rosso,Daniil Kvyat,Carlos Sainz,22,48,,,,,,0,
2016,13,Belgian Grand Prix,Williams,Felipe Massa,Valtteri Bottas,35,241,10,8,1.0,4.0,0,0,0
2016,13,Belgian Grand Prix,Williams,Valtteri Bottas,Felipe Massa,27,68,8,10,4.0,1.0,1,1,1
2016,14,Italian Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,36,244,4,3,12.0,15.0,0,0,1
2016,14,Italian Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,29,170,3,4,15.0,12.0,1,1,1
2016,14,Italian Grand Prix,Force India,Nico Hülkenberg,Sergio Pérez,29,107,10,8,1.0,4.0,0,0,0
2016,14,Italian Grand Prix,Force India,Sergio Pérez,Nico Hülkenberg,26,106,8,10,4.0,1.0,1,1,1
2016,14,Italian Grand Prix,Haas F1 Team,Esteban Gutiérrez,Romain Grosjean,25,51,13,11,0.0,0.0,0,1,0
2016,14,Italian Grand Prix,Haas F1 Team,Romain Grosjean,Esteban Gutiérrez,30,96,11,13,0.0,0.0,1,0,1
2016,14,Italian Grand Prix,McLaren,Fernando Alonso,Jenson Button,35,265,14,12,0.0,0.0,0,1,0
2016,14,Italian Grand Prix,McLaren,Jenson Button,Fernando Alonso,36,296,12,14,0.0,0.0,1,0,1
2016,14,Italian Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,31,180,2,1,18.0,25.0,0,1,1
2016,14,Italian Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,31,198,1,2,25.0,18.0,1,0,1
2016,14,Italian Grand Prix,Red Bull,Daniel Ricciardo,Max Verstappen,27,101,5,7,10.0,6.0,1,1,1
2016,14,Italian Grand Prix,Red Bull,Max Verstappen,Daniel Ricciardo,18,32,7,5,6.0,10.0,0,0,0
2016,14,Italian Grand Prix,Renault,Jolyon Palmer,Kevin Magnussen,25,12,,,,,,1,
2016,14,Italian Grand Prix,Renault,Kevin Magnussen,Jolyon Palmer,23,32,,,,,,0,
2016,14,Italian Grand Prix,Sauber,Felipe Nasr,Marcus Ericsson,24,31,,,,,,1,
2016,14,Italian Grand Prix,Sauber,Marcus Ericsson,Felipe Nasr,26,48,,,,,,0,
2016,14,Italian Grand Prix,Toro Rosso,Carlos Sainz,Daniil Kvyat,22,32,,,,,,1,
2016,14,Italian Grand Prix,Toro Rosso,Daniil Kvyat,Carlos Sainz,22,49,,,,,,0,
2016,14,Italian Grand Prix,Williams,Felipe Massa,Valtteri Bottas,35,242,9,6,2.0,8.0,0,0,0
2016,14,Italian Grand Prix,Williams,Valtteri Bottas,Felipe Massa,27,69,6,9,8.0,2.0,1,1,1
2016,15,Singapore Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,36,245,4,5,12.0,10.0,1,1,1
2016,15,Singapore Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,29,171,5,4,10.0,12.0,0,0,1
2016,15,Singapore Grand Prix,Force India,Nico Hülkenberg,Sergio Pérez,29,108,,,,,,1,
2016,15,Singapore Grand Prix,Force India,Sergio Pérez,Nico Hülkenberg,26,107,,,,,,0,
2016,15,Singapore Grand Prix,Haas F1 Team,Esteban Gutiérrez,Romain Grosjean,25,52,,,,,,1,
2016,15,Singapore Grand Prix,Haas F1 Team,Romain Grosjean,Esteban Gutiérrez,30,97,,,,,,0,
2016,15,Singapore Grand Prix,Manor Marussia,Esteban Ocon,Pascal Wehrlein,20,2,18,16,0.0,0.0,0,0,0
2016,15,Singapore Grand Prix,Manor Marussia,Pascal Wehrlein,Esteban Ocon,21,14,16,18,0.0,0.0,1,1,1
2016,15,Singapore Grand Prix,McLaren,Fernando Alonso,Jenson Button,35,266,,,,,,1,
2016,15,Singapore Grand Prix,McLaren,Jenson Button,Fernando Alonso,36,297,,,,,,0,
2016,15,Singapore Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,31,181,3,1,15.0,25.0,0,0,0
2016,15,Singapore Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,31,199,1,3,25.0,15.0,1,1,1
2016,15,Singapore Grand Prix,Red Bull,Daniel Ricciardo,Max Verstappen,27,102,2,6,18.0,8.0,1,1,1
2016,15,Singapore Grand Prix,Red Bull,Max Verstappen,Daniel Ricciardo,18,33,6,2,8.0,18.0,0,0,0
2016,15,Singapore Grand Prix,Renault,Jolyon Palmer,Kevin Magnussen,25,13,15,10,0.0,1.0,0,0,0
2016,15,Singapore Grand Prix,Renault,Kevin Magnussen,Jolyon Palmer,23,33,10,15,1.0,0.0,1,1,1
2016,15,Singapore Grand Prix,Sauber,Felipe Nasr,Marcus Ericsson,24,32,13,17,0.0,0.0,1,0,1
2016,15,Singapore Grand Prix,Sauber,Marcus Ericsson,Felipe Nasr,26,49,17,13,0.0,0.0,0,1,0
2016,15,Singapore Grand Prix,Toro Rosso,Carlos Sainz,Daniil Kvyat,22,33,14,9,0.0,2.0,0,1,0
2016,15,Singapore Grand Prix,Toro Rosso,Daniil Kvyat,Carlos Sainz,22,50,9,14,2.0,0.0,1,0,1
2016,15,Singapore Grand Prix,Williams,Felipe Massa,Valtteri Bottas,35,243,,,,,,0,
2016,15,Singapore Grand Prix,Williams,Valtteri Bottas,Felipe Massa,27,70,,,,,,1,
2016,16,Malaysian Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,36,246,,,,,,0,
2016,16,Malaysian Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,29,172,,,,,,1,
2016,16,Malaysian Grand Prix,Force India,Nico Hülkenberg,Sergio Pérez,29,109,8,6,4.0,8.0,0,0,0
2016,16,Malaysian Grand Prix,Force India,Sergio Pérez,Nico Hülkenberg,26,108,6,8,8.0,4.0,1,1,1
2016,16,Malaysian Grand Prix,Haas F1 Team,Esteban Gutiérrez,Romain Grosjean,25,53,,,,,,0,
2016,16,Malaysian Grand Prix,Haas F1 Team,Romain Grosjean,Esteban Gutiérrez,30,97,,,,,,1,
2016,16,Malaysian Grand Prix,Manor Marussia,Esteban Ocon,Pascal Wehrlein,20,3,16,15,0.0,0.0,0,1,1
2016,16,Malaysian Grand Prix,Manor Marussia,Pascal Wehrlein,Esteban Ocon,21,15,15,16,0.0,0.0,1,0,1
2016,16,Malaysian Grand Prix,McLaren,Fernando Alonso,Jenson Button,35,267,7,9,6.0,2.0,1,0,1
2016,16,Malaysian Grand Prix,McLaren,Jenson Button,Fernando Alonso,36,298,9,7,2.0,6.0,0,1,0
2016,16,Malaysian Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,31,182,,,,,,1,
2016,16,Malaysian Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,31,200,,,,,,0,
2016,16,Malaysian Grand Prix,Red Bull,Daniel Ricciardo,Max Verstappen,27,103,1,2,25.0,18.0,1,0,1
2016,16,Malaysian Grand Prix,Red Bull,Max Verstappen,Daniel Ricciardo,19,34,2,1,18.0,25.0,0,1,1
2016,16,Malaysian Grand Prix,Renault,Jolyon Palmer,Kevin Magnussen,25,14,,,,,,0,
2016,16,Malaysian Grand Prix,Renault,Kevin Magnussen,Jolyon Palmer,23,34,,,,,,1,
2016,16,Malaysian Grand Prix,Sauber,Felipe Nasr,Marcus Ericsson,24,33,,,,,,0,
2016,16,Malaysian Grand Prix,Sauber,Marcus Ericsson,Felipe Nasr,26,50,,,,,,1,
2016,16,Malaysian Grand Prix,Toro Rosso,Carlos Sainz,Daniil Kvyat,22,34,11,14,0.0,0.0,1,0,1
2016,16,Malaysian Grand Prix,Toro Rosso,Daniil Kvyat,Carlos Sainz,22,51,14,11,0.0,0.0,0,1,0
2016,16,Malaysian Grand Prix,Williams,Felipe Massa,Valtteri Bottas,35,244,13,5,0.0,10.0,0,1,0
2016,16,Malaysian Grand Prix,Williams,Valtteri Bottas,Felipe Massa,27,71,5,13,10.0,0.0,1,0,1
2016,17,Japanese Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,36,247,5,4,10.0,12.0,0,1,1
2016,17,Japanese Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,29,173,4,5,12.0,10.0,1,0,1
2016,17,Japanese Grand Prix,Force India,Nico Hülkenberg,Sergio Pérez,29,110,8,7,4.0,6.0,0,0,1
2016,17,Japanese Grand Prix,Force India,Sergio Pérez,Nico Hülkenberg,26,109,7,8,6.0,4.0,1,1,1
2016,17,Japanese Grand Prix,Haas F1 Team,Esteban Gutiérrez,Romain Grosjean,25,54,20,11,0.0,0.0,0,0,0
2016,17,Japanese Grand Prix,Haas F1 Team,Romain Grosjean,Esteban Gutiérrez,30,98,11,20,0.0,0.0,1,1,1
2016,17,Japanese Grand Prix,Manor Marussia,Esteban Ocon,Pascal Wehrlein,20,4,21,22,0.0,0.0,1,1,1
2016,17,Japanese Grand Prix,Manor Marussia,Pascal Wehrlein,Esteban Ocon,21,16,22,21,0.0,0.0,0,0,1
2016,17,Japanese Grand Prix,McLaren,Fernando Alonso,Jenson Button,35,268,16,18,0.0,0.0,1,1,1
2016,17,Japanese Grand Prix,McLaren,Jenson Button,Fernando Alonso,36,299,18,16,0.0,0.0,0,0,0
2016,17,Japanese Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,31,183,3,1,15.0,25.0,0,0,0
2016,17,Japanese Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,31,201,1,3,25.0,15.0,1,1,1
2016,17,Japanese Grand Prix,Red Bull,Daniel Ricciardo,Max Verstappen,27,104,6,2,8.0,18.0,0,0,0
2016,17,Japanese Grand Prix,Red Bull,Max Verstappen,Daniel Ricciardo,19,35,2,6,18.0,8.0,1,1,1
2016,17,Japanese Grand Prix,Renault,Jolyon Palmer,Kevin Magnussen,25,15,12,14,0.0,0.0,1,1,1
2016,17,Japanese Grand Prix,Renault,Kevin Magnussen,Jolyon Palmer,24,35,14,12,0.0,0.0,0,0,0
2016,17,Japanese Grand Prix,Sauber,Felipe Nasr,Marcus Ericsson,24,34,19,15,0.0,0.0,0,0,0
2016,17,Japanese Grand Prix,Sauber,Marcus Ericsson,Felipe Nasr,26,51,15,19,0.0,0.0,1,1,1
2016,17,Japanese Grand Prix,Toro Rosso,Carlos Sainz,Daniil Kvyat,22,35,17,13,0.0,0.0,0,0,0
2016,17,Japanese Grand Prix,Toro Rosso,Daniil Kvyat,Carlos Sainz,22,52,13,17,0.0,0.0,1,1,1
2016,17,Japanese Grand Prix,Williams,Felipe Massa,Valtteri Bottas,35,245,9,10,2.0,1.0,1,0,1
2016,17,Japanese Grand Prix,Williams,Valtteri Bottas,Felipe Massa,27,72,10,9,1.0,2.0,0,1,1
2016,18,United States Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,37,248,,,,,,1,
2016,18,United States Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,29,174,,,,,,0,
2016,18,United States Grand Prix,Force India,Nico Hülkenberg,Sergio Pérez,29,111,,,,,,1,
2016,18,United States Grand Prix,Force India,Sergio Pérez,Nico Hülkenberg,26,110,,,,,,0,
2016,18,United States Grand Prix,Haas F1 Team,Esteban Gutiérrez,Romain Grosjean,25,55,,,,,,1,
2016,18,United States Grand Prix,Haas F1 Team,Romain Grosjean,Esteban Gutiérrez,30,99,,,,,,0,
2016,18,United States Grand Prix,Manor Marussia,Esteban Ocon,Pascal Wehrlein,20,5,18,17,0.0,0.0,0,0,1
2016,18,United States Grand Prix,Manor Marussia,Pascal Wehrlein,Esteban Ocon,22,17,17,18,0.0,0.0,1,1,1
2016,18,United States Grand Prix,McLaren,Fernando Alonso,Jenson Button,35,269,5,9,10.0,2.0,1,1,1
2016,18,United States Grand Prix,McLaren,Jenson Button,Fernando Alonso,36,300,9,5,2.0,10.0,0,0,0
2016,18,United States Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,31,184,1,2,25.0,18.0,1,1,1
2016,18,United States Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,31,202,2,1,18.0,25.0,0,0,1
2016,18,United States Grand Prix,Red Bull,Daniel Ricciardo,Max Verstappen,27,105,,,,,,1,
2016,18,United States Grand Prix,Red Bull,Max Verstappen,Daniel Ricciardo,19,36,,,,,,0,
2016,18,United States Grand Prix,Renault,Jolyon Palmer,Kevin Magnussen,25,16,13,12,0.0,0.0,0,1,1
2016,18,United States Grand Prix,Renault,Kevin Magnussen,Jolyon Palmer,24,36,12,13,0.0,0.0,1,0,1
2016,18,United States Grand Prix,Sauber,Felipe Nasr,Marcus Ericsson,24,35,15,14,0.0,0.0,0,0,1
2016,18,United States Grand Prix,Sauber,Marcus Ericsson,Felipe Nasr,26,52,14,15,0.0,0.0,1,1,1
2016,18,United States Grand Prix,Toro Rosso,Carlos Sainz,Daniil Kvyat,22,36,6,11,8.0,0.0,1,1,1
2016,18,United States Grand Prix,Toro Rosso,Daniil Kvyat,Carlos Sainz,22,53,11,6,0.0,8.0,0,0,0
2016,18,United States Grand Prix,Williams,Felipe Massa,Valtteri Bottas,35,246,7,16,6.0,0.0,1,0,1
2016,18,United States Grand Prix,Williams,Valtteri Bottas,Felipe Massa,27,73,16,7,0.0,6.0,0,1,0
2016,19,Mexican Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,37,249,6,5,8.0,10.0,0,1,1
2016,19,Mexican Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,29,175,5,6,10.0,8.0,1,0,1
2016,19,Mexican Grand Prix,Force India,Nico Hülkenberg,Sergio Pérez,29,112,7,10,6.0,1.0,1,1,1
2016,19,Mexican Grand Prix,Force India,Sergio Pérez,Nico Hülkenberg,26,111,10,7,1.0,6.0,0,0,0
2016,19,Mexican Grand Prix,Haas F1 Team,Esteban Gutiérrez,Romain Grosjean,25,56,19,20,0.0,0.0,1,1,1
2016,19,Mexican Grand Prix,Haas F1 Team,Romain Grosjean,Esteban Gutiérrez,30,100,20,19,0.0,0.0,0,0,1
2016,19,Mexican Grand Prix,Manor Marussia,Esteban Ocon,Pascal Wehrlein,20,6,,,,,,0,
2016,19,Mexican Grand Prix,Manor Marussia,Pascal Wehrlein,Esteban Ocon,22,18,,,,,,1,
2016,19,Mexican Grand Prix,McLaren,Fernando Alonso,Jenson Button,35,270,13,12,0.0,0.0,0,1,1
2016,19,Mexican Grand Prix,McLaren,Jenson Button,Fernando Alonso,36,301,12,13,0.0,0.0,1,0,1
2016,19,Mexican Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,31,185,1,2,25.0,18.0,1,1,1
2016,19,Mexican Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,31,203,2,1,18.0,25.0,0,0,1
2016,19,Mexican Grand Prix,Red Bull,Daniel Ricciardo,Max Verstappen,27,106,3,4,15.0,12.0,1,0,1
2016,19,Mexican Grand Prix,Red Bull,Max Verstappen,Daniel Ricciardo,19,37,4,3,12.0,15.0,0,1,1
2016,19,Mexican Grand Prix,Renault,Jolyon Palmer,Kevin Magnussen,25,17,14,17,0.0,0.0,1,,1
2016,19,Mexican Grand Prix,Renault,Kevin Magnussen,Jolyon Palmer,24,37,17,14,0.0,0.0,0,,0
2016,19,Mexican Grand Prix,Sauber,Felipe Nasr,Marcus Ericsson,24,36,15,11,0.0,0.0,0,0,0
2016,19,Mexican Grand Prix,Sauber,Marcus Ericsson,Felipe Nasr,26,53,11,15,0.0,0.0,1,1,1
2016,19,Mexican Grand Prix,Toro Rosso,Carlos Sainz,Daniil Kvyat,22,37,16,18,0.0,0.0,1,1,1
2016,19,Mexican Grand Prix,Toro Rosso,Daniil Kvyat,Carlos Sainz,22,54,18,16,0.0,0.0,0,0,0
2016,19,Mexican Grand Prix,Williams,Felipe Massa,Valtteri Bottas,35,247,9,8,2.0,4.0,0,0,1
2016,19,Mexican Grand Prix,Williams,Valtteri Bottas,Felipe Massa,27,74,8,9,4.0,2.0,1,1,1
2016,20,Brazilian Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,37,250,,,,,,1,
2016,20,Brazilian Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,29,176,,,,,,0,
2016,20,Brazilian Grand Prix,Force India,Nico Hülkenberg,Sergio Pérez,29,113,7,4,6.0,12.0,0,1,0
2016,20,Brazilian Grand Prix,Force India,Sergio Pérez,Nico Hülkenberg,26,112,4,7,12.0,6.0,1,0,1
2016,20,Brazilian Grand Prix,Haas F1 Team,Esteban Gutiérrez,Romain Grosjean,25,57,,,,,,0,
2016,20,Brazilian Grand Prix,Haas F1 Team,Romain Grosjean,Esteban Gutiérrez,30,101,,,,,,1,
2016,20,Brazilian Grand Prix,Manor Marussia,Esteban Ocon,Pascal Wehrlein,20,7,12,15,0.0,0.0,1,0,1
2016,20,Brazilian Grand Prix,Manor Marussia,Pascal Wehrlein,Esteban Ocon,22,19,15,12,0.0,0.0,0,1,0
2016,20,Brazilian Grand Prix,McLaren,Fernando Alonso,Jenson Button,35,271,10,16,1.0,0.0,1,1,1
2016,20,Brazilian Grand Prix,McLaren,Jenson Button,Fernando Alonso,36,302,16,10,0.0,1.0,0,0,0
2016,20,Brazilian Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,31,186,1,2,25.0,18.0,1,1,1
2016,20,Brazilian Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,31,204,2,1,18.0,25.0,0,0,1
2016,20,Brazilian Grand Prix,Red Bull,Daniel Ricciardo,Max Verstappen,27,107,8,3,4.0,15.0,0,0,0
2016,20,Brazilian Grand Prix,Red Bull,Max Verstappen,Daniel Ricciardo,19,38,3,8,15.0,4.0,1,1,1
2016,20,Brazilian Grand Prix,Renault,Jolyon Palmer,Kevin Magnussen,25,18,,,,,,1,
2016,20,Brazilian Grand Prix,Renault,Kevin Magnussen,Jolyon Palmer,24,38,,,,,,0,
2016,20,Brazilian Grand Prix,Sauber,Felipe Nasr,Marcus Ericsson,24,37,,,,,,0,
2016,20,Brazilian Grand Prix,Sauber,Marcus Ericsson,Felipe Nasr,26,54,,,,,,1,
2016,20,Brazilian Grand Prix,Toro Rosso,Carlos Sainz,Daniil Kvyat,22,38,6,13,8.0,0.0,1,0,1
2016,20,Brazilian Grand Prix,Toro Rosso,Daniil Kvyat,Carlos Sainz,22,55,13,6,0.0,8.0,0,1,0
2016,20,Brazilian Grand Prix,Williams,Felipe Massa,Valtteri Bottas,35,248,,,,,,0,
2016,20,Brazilian Grand Prix,Williams,Valtteri Bottas,Felipe Massa,27,75,,,,,,1,
2016,21,Abu Dhabi Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,37,251,6,3,8.0,15.0,0,1,0
2016,21,Abu Dhabi Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,29,177,3,6,15.0,8.0,1,0,1
2016,21,Abu Dhabi Grand Prix,Force India,Nico Hülkenberg,Sergio Pérez,29,114,7,8,6.0,4.0,1,1,1
2016,21,Abu Dhabi Grand Prix,Force India,Sergio Pérez,Nico Hülkenberg,26,113,8,7,4.0,6.0,0,0,1
2016,21,Abu Dhabi Grand Prix,Haas F1 Team,Esteban Gutiérrez,Romain Grosjean,25,58,12,11,0.0,0.0,0,1,1
2016,21,Abu Dhabi Grand Prix,Haas F1 Team,Romain Grosjean,Esteban Gutiérrez,30,101,11,12,0.0,0.0,1,0,1
2016,21,Abu Dhabi Grand Prix,Manor Marussia,Esteban Ocon,Pascal Wehrlein,20,8,13,14,0.0,0.0,1,0,1
2016,21,Abu Dhabi Grand Prix,Manor Marussia,Pascal Wehrlein,Esteban Ocon,22,20,14,13,0.0,0.0,0,1,1
2016,21,Abu Dhabi Grand Prix,McLaren,Fernando Alonso,Jenson Button,35,272,,,,,,1,
2016,21,Abu Dhabi Grand Prix,McLaren,Jenson Button,Fernando Alonso,36,303,,,,,,0,
2016,21,Abu Dhabi Grand Prix,Mercedes,Lewis Hamilton,Nico Rosberg,31,187,1,2,25.0,18.0,1,1,1
2016,21,Abu Dhabi Grand Prix,Mercedes,Nico Rosberg,Lewis Hamilton,31,205,2,1,18.0,25.0,0,0,1
2016,21,Abu Dhabi Grand Prix,Red Bull,Daniel Ricciardo,Max Verstappen,27,108,5,4,10.0,12.0,0,1,1
2016,21,Abu Dhabi Grand Prix,Red Bull,Max Verstappen,Daniel Ricciardo,19,39,4,5,12.0,10.0,1,0,1
2016,21,Abu Dhabi Grand Prix,Renault,Jolyon Palmer,Kevin Magnussen,25,19,,,,,,1,
2016,21,Abu Dhabi Grand Prix,Renault,Kevin Magnussen,Jolyon Palmer,24,39,,,,,,0,
2016,21,Abu Dhabi Grand Prix,Sauber,Felipe Nasr,Marcus Ericsson,24,38,16,15,0.0,0.0,0,1,1
2016,21,Abu Dhabi Grand Prix,Sauber,Marcus Ericsson,Felipe Nasr,26,55,15,16,0.0,0.0,1,0,1
2016,21,Abu Dhabi Grand Prix,Toro Rosso,Carlos Sainz,Daniil Kvyat,22,39,,,,,,0,
2016,21,Abu Dhabi Grand Prix,Toro Rosso,Daniil Kvyat,Carlos Sainz,22,56,,,,,,1,
2016,21,Abu Dhabi Grand Prix,Williams,Felipe Massa,Valtteri Bottas,35,249,,,,,,1,
2016,21,Abu Dhabi Grand Prix,Williams,Valtteri Bottas,Felipe Massa,27,76,,,,,,0,
2017,1,Australian Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,37,252,4,1,12.0,25.0,0,0,0
2017,1,Australian Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,29,178,1,4,25.0,12.0,1,1,1
2017,1,Australian Grand Prix,Force India,Esteban Ocon,Sergio Pérez,20,9,10,7,1.0,6.0,0,0,0
2017,1,Australian Grand Prix,Force India,Sergio Pérez,Esteban Ocon,27,114,7,10,6.0,1.0,1,1,1
2017,1,Australian Grand Prix,Haas F1 Team,Kevin Magnussen,Romain Grosjean,24,40,,,,,,0,
2017,1,Australian Grand Prix,Haas F1 Team,Romain Grosjean,Kevin Magnussen,30,102,,,,,,1,
2017,1,Australian Grand Prix,McLaren,Fernando Alonso,Stoffel Vandoorne,35,273,,,,,,1,
2017,1,Australian Grand Prix,McLaren,Stoffel Vandoorne,Fernando Alonso,25,1,,,,,,0,
2017,1,Australian Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,32,188,2,3,18.0,15.0,1,1,1
2017,1,Australian Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,27,77,3,2,15.0,18.0,0,0,1
2017,1,Australian Grand Prix,Red Bull,Daniel Ricciardo,Max Verstappen,27,109,,,,,,0,
2017,1,Australian Grand Prix,Red Bull,Max Verstappen,Daniel Ricciardo,19,40,,,,,,1,
2017,1,Australian Grand Prix,Renault,Jolyon Palmer,Nico Hülkenberg,26,20,,,,,,0,
2017,1,Australian Grand Prix,Renault,Nico Hülkenberg,Jolyon Palmer,29,115,,,,,,1,
2017,1,Australian Grand Prix,Sauber,Antonio Giovinazzi,Marcus Ericsson,23,0,,,,,,0,
2017,1,Australian Grand Prix,Sauber,Marcus Ericsson,Antonio Giovinazzi,26,56,,,,,,1,
2017,1,Australian Grand Prix,Toro Rosso,Carlos Sainz,Daniil Kvyat,22,40,8,9,4.0,2.0,1,1,1
2017,1,Australian Grand Prix,Toro Rosso,Daniil Kvyat,Carlos Sainz,22,57,9,8,2.0,4.0,0,0,1
2017,1,Australian Grand Prix,Williams,Felipe Massa,Lance Stroll,35,250,,,,,,1,
2017,1,Australian Grand Prix,Williams,Lance Stroll,Felipe Massa,18,0,,,,,,0,
2017,2,Chinese Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,37,253,5,2,10.0,18.0,0,0,0
2017,2,Chinese Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,29,179,2,5,18.0,10.0,1,1,1
2017,2,Chinese Grand Prix,Force India,Esteban Ocon,Sergio Pérez,20,10,10,9,1.0,2.0,0,0,1
2017,2,Chinese Grand Prix,Force India,Sergio Pérez,Esteban Ocon,27,115,9,10,2.0,1.0,1,1,1
2017,2,Chinese Grand Prix,Haas F1 Team,Kevin Magnussen,Romain Grosjean,24,41,8,11,4.0,0.0,1,1,1
2017,2,Chinese Grand Prix,Haas F1 Team,Romain Grosjean,Kevin Magnussen,30,103,11,8,0.0,4.0,0,0,0
2017,2,Chinese Grand Prix,McLaren,Fernando Alonso,Stoffel Vandoorne,35,274,,,,,,1,
2017,2,Chinese Grand Prix,McLaren,Stoffel Vandoorne,Fernando Alonso,25,2,,,,,,0,
2017,2,Chinese Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,32,189,1,6,25.0,8.0,1,1,1
2017,2,Chinese Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,27,78,6,1,8.0,25.0,0,0,0
2017,2,Chinese Grand Prix,Red Bull,Daniel Ricciardo,Max Verstappen,27,110,4,3,12.0,15.0,0,1,1
2017,2,Chinese Grand Prix,Red Bull,Max Verstappen,Daniel Ricciardo,19,41,3,4,15.0,12.0,1,0,1
2017,2,Chinese Grand Prix,Renault,Jolyon Palmer,Nico Hülkenberg,26,21,13,12,0.0,0.0,0,0,1
2017,2,Chinese Grand Prix,Renault,Nico Hülkenberg,Jolyon Palmer,29,116,12,13,0.0,0.0,1,1,1
2017,2,Chinese Grand Prix,Sauber,Antonio Giovinazzi,Marcus Ericsson,23,1,,,,,,0,
2017,2,Chinese Grand Prix,Sauber,Marcus Ericsson,Antonio Giovinazzi,26,57,,,,,,1,
2017,2,Chinese Grand Prix,Toro Rosso,Carlos Sainz,Daniil Kvyat,22,41,,,,,,0,
2017,2,Chinese Grand Prix,Toro Rosso,Daniil Kvyat,Carlos Sainz,22,58,,,,,,1,
2017,2,Chinese Grand Prix,Williams,Felipe Massa,Lance Stroll,35,251,,,,,,1,
2017,2,Chinese Grand Prix,Williams,Lance Stroll,Felipe Massa,18,1,,,,,,0,
2017,3,Bahrain Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,37,254,4,1,12.0,25.0,0,0,0
2017,3,Bahrain Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,29,180,1,4,25.0,12.0,1,1,1
2017,3,Bahrain Grand Prix,Force India,Esteban Ocon,Sergio Pérez,20,11,10,7,1.0,6.0,0,1,0
2017,3,Bahrain Grand Prix,Force India,Sergio Pérez,Esteban Ocon,27,116,7,10,6.0,1.0,1,0,1
2017,3,Bahrain Grand Prix,Haas F1 Team,Kevin Magnussen,Romain Grosjean,24,42,,,,,,0,
2017,3,Bahrain Grand Prix,Haas F1 Team,Romain Grosjean,Kevin Magnussen,30,104,,,,,,1,
2017,3,Bahrain Grand Prix,McLaren,Fernando Alonso,Stoffel Vandoorne,35,275,,,,,,1,
2017,3,Bahrain Grand Prix,McLaren,Stoffel Vandoorne,Fernando Alonso,25,3,,,,,,0,
2017,3,Bahrain Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,32,190,2,3,18.0,15.0,1,0,1
2017,3,Bahrain Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,27,79,3,2,15.0,18.0,0,1,1
2017,3,Bahrain Grand Prix,Red Bull,Daniel Ricciardo,Max Verstappen,27,111,,,,,,1,
2017,3,Bahrain Grand Prix,Red Bull,Max Verstappen,Daniel Ricciardo,19,42,,,,,,0,
2017,3,Bahrain Grand Prix,Renault,Jolyon Palmer,Nico Hülkenberg,26,22,13,9,0.0,2.0,0,0,0
2017,3,Bahrain Grand Prix,Renault,Nico Hülkenberg,Jolyon Palmer,29,117,9,13,2.0,0.0,1,1,1
2017,3,Bahrain Grand Prix,Sauber,Marcus Ericsson,Pascal Wehrlein,26,58,,,,,,0,
2017,3,Bahrain Grand Prix,Sauber,Pascal Wehrlein,Marcus Ericsson,22,21,,,,,,1,
2017,3,Bahrain Grand Prix,Toro Rosso,Carlos Sainz,Daniil Kvyat,22,42,,,,,,0,
2017,3,Bahrain Grand Prix,Toro Rosso,Daniil Kvyat,Carlos Sainz,22,59,,,,,,1,
2017,3,Bahrain Grand Prix,Williams,Felipe Massa,Lance Stroll,35,252,,,,,,1,
2017,3,Bahrain Grand Prix,Williams,Lance Stroll,Felipe Massa,18,2,,,,,,0,
2017,4,Russian Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,37,255,3,2,15.0,18.0,0,0,1
2017,4,Russian Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,29,181,2,3,18.0,15.0,1,1,1
2017,4,Russian Grand Prix,Force India,Esteban Ocon,Sergio Pérez,20,12,7,6,6.0,8.0,0,0,1
2017,4,Russian Grand Prix,Force India,Sergio Pérez,Esteban Ocon,27,117,6,7,8.0,6.0,1,1,1
2017,4,Russian Grand Prix,Haas F1 Team,Kevin Magnussen,Romain Grosjean,24,43,,,,,,1,
2017,4,Russian Grand Prix,Haas F1 Team,Romain Grosjean,Kevin Magnussen,31,105,,,,,,0,
2017,4,Russian Grand Prix,McLaren,Fernando Alonso,Stoffel Vandoorne,35,276,,,,,,1,
2017,4,Russian Grand Prix,McLaren,Stoffel Vandoorne,Fernando Alonso,25,4,,,,,,0,
2017,4,Russian Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,32,191,4,1,12.0,25.0,0,0,0
2017,4,Russian Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,27,80,1,4,25.0,12.0,1,1,1
2017,4,Russian Grand Prix,Red Bull,Daniel Ricciardo,Max Verstappen,27,112,,,,,,1,
2017,4,Russian Grand Prix,Red Bull,Max Verstappen,Daniel Ricciardo,19,43,,,,,,0,
2017,4,Russian Grand Prix,Renault,Jolyon Palmer,Nico Hülkenberg,26,23,,,,,,0,
2017,4,Russian Grand Prix,Renault,Nico Hülkenberg,Jolyon Palmer,29,118,,,,,,1,
2017,4,Russian Grand Prix,Sauber,Marcus Ericsson,Pascal Wehrlein,26,59,15,16,0.0,0.0,1,0,1
2017,4,Russian Grand Prix,Sauber,Pascal Wehrlein,Marcus Ericsson,22,22,16,15,0.0,0.0,0,1,1
2017,4,Russian Grand Prix,Toro Rosso,Carlos Sainz,Daniil Kvyat,22,43,10,12,1.0,0.0,1,1,1
2017,4,Russian Grand Prix,Toro Rosso,Daniil Kvyat,Carlos Sainz,23,60,12,10,0.0,1.0,0,0,0
2017,4,Russian Grand Prix,Williams,Felipe Massa,Lance Stroll,36,253,9,11,2.0,0.0,1,1,1
2017,4,Russian Grand Prix,Williams,Lance Stroll,Felipe Massa,18,3,11,9,0.0,2.0,0,0,0
2017,5,Spanish Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,37,256,,,,,,0,
2017,5,Spanish Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,29,182,,,,,,1,
2017,5,Spanish Grand Prix,Force India,Esteban Ocon,Sergio Pérez,20,13,5,4,10.0,12.0,0,0,1
2017,5,Spanish Grand Prix,Force India,Sergio Pérez,Esteban Ocon,27,118,4,5,12.0,10.0,1,1,1
2017,5,Spanish Grand Prix,Haas F1 Team,Kevin Magnussen,Romain Grosjean,24,44,14,10,0.0,1.0,0,1,0
2017,5,Spanish Grand Prix,Haas F1 Team,Romain Grosjean,Kevin Magnussen,31,106,10,14,1.0,0.0,1,0,1
2017,5,Spanish Grand Prix,McLaren,Fernando Alonso,Stoffel Vandoorne,35,276,,,,,,1,
2017,5,Spanish Grand Prix,McLaren,Stoffel Vandoorne,Fernando Alonso,25,5,,,,,,0,
2017,5,Spanish Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,32,192,,,,,,1,
2017,5,Spanish Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,27,81,,,,,,0,
2017,5,Spanish Grand Prix,Red Bull,Daniel Ricciardo,Max Verstappen,27,113,,,,,,0,
2017,5,Spanish Grand Prix,Red Bull,Max Verstappen,Daniel Ricciardo,19,44,,,,,,1,
2017,5,Spanish Grand Prix,Renault,Jolyon Palmer,Nico Hülkenberg,26,24,15,6,0.0,8.0,0,0,0
2017,5,Spanish Grand Prix,Renault,Nico Hülkenberg,Jolyon Palmer,29,119,6,15,8.0,0.0,1,1,1
2017,5,Spanish Grand Prix,Sauber,Marcus Ericsson,Pascal Wehrlein,26,60,11,8,0.0,4.0,0,0,0
2017,5,Spanish Grand Prix,Sauber,Pascal Wehrlein,Marcus Ericsson,22,23,8,11,4.0,0.0,1,1,1
2017,5,Spanish Grand Prix,Toro Rosso,Carlos Sainz,Daniil Kvyat,22,44,7,9,6.0,2.0,1,1,1
2017,5,Spanish Grand Prix,Toro Rosso,Daniil Kvyat,Carlos Sainz,23,61,9,7,2.0,6.0,0,0,0
2017,5,Spanish Grand Prix,Williams,Felipe Massa,Lance Stroll,36,254,13,16,0.0,0.0,1,1,1
2017,5,Spanish Grand Prix,Williams,Lance Stroll,Felipe Massa,18,4,16,13,0.0,0.0,0,0,0
2017,6,Monaco Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,37,257,2,1,18.0,25.0,0,1,1
2017,6,Monaco Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,29,183,1,2,25.0,18.0,1,0,1
2017,6,Monaco Grand Prix,Force India,Esteban Ocon,Sergio Pérez,20,14,12,13,0.0,0.0,1,0,1
2017,6,Monaco Grand Prix,Force India,Sergio Pérez,Esteban Ocon,27,119,13,12,0.0,0.0,0,1,1
2017,6,Monaco Grand Prix,Haas F1 Team,Kevin Magnussen,Romain Grosjean,24,45,10,8,1.0,4.0,0,0,0
2017,6,Monaco Grand Prix,Haas F1 Team,Romain Grosjean,Kevin Magnussen,31,107,8,10,4.0,1.0,1,1,1
2017,6,Monaco Grand Prix,McLaren,Jenson Button,Stoffel Vandoorne,37,304,,,,,,1,
2017,6,Monaco Grand Prix,McLaren,Stoffel Vandoorne,Jenson Button,25,6,,,,,,0,
2017,6,Monaco Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,32,193,7,4,6.0,12.0,0,0,0
2017,6,Monaco Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,27,82,4,7,12.0,6.0,1,1,1
2017,6,Monaco Grand Prix,Red Bull,Daniel Ricciardo,Max Verstappen,27,114,3,5,15.0,10.0,1,0,1
2017,6,Monaco Grand Prix,Red Bull,Max Verstappen,Daniel Ricciardo,19,45,5,3,10.0,15.0,0,1,0
2017,6,Monaco Grand Prix,Renault,Jolyon Palmer,Nico Hülkenberg,26,25,,,,,,0,
2017,6,Monaco Grand Prix,Renault,Nico Hülkenberg,Jolyon Palmer,29,120,,,,,,1,
2017,6,Monaco Grand Prix,Sauber,Marcus Ericsson,Pascal Wehrlein,26,61,,,,,,0,
2017,6,Monaco Grand Prix,Sauber,Pascal Wehrlein,Marcus Ericsson,22,24,,,,,,1,
2017,6,Monaco Grand Prix,Toro Rosso,Carlos Sainz,Daniil Kvyat,22,45,,,,,,1,
2017,6,Monaco Grand Prix,Toro Rosso,Daniil Kvyat,Carlos Sainz,23,62,,,,,,0,
2017,6,Monaco Grand Prix,Williams,Felipe Massa,Lance Stroll,36,255,,,,,,1,
2017,6,Monaco Grand Prix,Williams,Lance Stroll,Felipe Massa,18,5,,,,,,0,
2017,7,Canadian Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,37,258,7,4,6.0,12.0,0,0,0
2017,7,Canadian Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,29,184,4,7,12.0,6.0,1,1,1
2017,7,Canadian Grand Prix,Force India,Esteban Ocon,Sergio Pérez,20,15,6,5,8.0,10.0,0,0,1
2017,7,Canadian Grand Prix,Force India,Sergio Pérez,Esteban Ocon,27,120,5,6,10.0,8.0,1,1,1
2017,7,Canadian Grand Prix,Haas F1 Team,Kevin Magnussen,Romain Grosjean,24,46,12,10,0.0,1.0,0,0,0
2017,7,Canadian Grand Prix,Haas F1 Team,Romain Grosjean,Kevin Magnussen,31,108,10,12,1.0,0.0,1,1,1
2017,7,Canadian Grand Prix,McLaren,Fernando Alonso,Stoffel Vandoorne,35,277,,,,,,1,
2017,7,Canadian Grand Prix,McLaren,Stoffel Vandoorne,Fernando Alonso,25,7,,,,,,0,
2017,7,Canadian Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,32,194,1,2,25.0,18.0,1,1,1
2017,7,Canadian Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,27,83,2,1,18.0,25.0,0,0,1
2017,7,Canadian Grand Prix,Red Bull,Daniel Ricciardo,Max Verstappen,27,115,,,,,,0,
2017,7,Canadian Grand Prix,Red Bull,Max Verstappen,Daniel Ricciardo,19,46,,,,,,1,
2017,7,Canadian Grand Prix,Renault,Jolyon Palmer,Nico Hülkenberg,26,26,11,8,0.0,4.0,0,0,0
2017,7,Canadian Grand Prix,Renault,Nico Hülkenberg,Jolyon Palmer,29,121,8,11,4.0,0.0,1,1,1
2017,7,Canadian Grand Prix,Sauber,Marcus Ericsson,Pascal Wehrlein,26,62,13,15,0.0,0.0,1,1,1
2017,7,Canadian Grand Prix,Sauber,Pascal Wehrlein,Marcus Ericsson,22,25,15,13,0.0,0.0,0,0,0
2017,7,Canadian Grand Prix,Toro Rosso,Carlos Sainz,Daniil Kvyat,22,46,,,,,,0,
2017,7,Canadian Grand Prix,Toro Rosso,Daniil Kvyat,Carlos Sainz,23,63,,,,,,1,
2017,7,Canadian Grand Prix,Williams,Felipe Massa,Lance Stroll,36,256,,,,,,1,
2017,7,Canadian Grand Prix,Williams,Lance Stroll,Felipe Massa,18,6,,,,,,0,
2017,8,Azerbaijan Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,37,259,,,,,,1,
2017,8,Azerbaijan Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,29,185,,,,,,0,
2017,8,Azerbaijan Grand Prix,Force India,Esteban Ocon,Sergio Pérez,20,16,,,,,,0,
2017,8,Azerbaijan Grand Prix,Force India,Sergio Pérez,Esteban Ocon,27,121,,,,,,1,
2017,8,Azerbaijan Grand Prix,Haas F1 Team,Kevin Magnussen,Romain Grosjean,24,47,7,13,6.0,0.0,1,1,1
2017,8,Azerbaijan Grand Prix,Haas F1 Team,Romain Grosjean,Kevin Magnussen,31,109,13,7,0.0,6.0,0,0,0
2017,8,Azerbaijan Grand Prix,McLaren,Fernando Alonso,Stoffel Vandoorne,35,278,9,12,2.0,0.0,1,1,1
2017,8,Azerbaijan Grand Prix,McLaren,Stoffel Vandoorne,Fernando Alonso,25,8,12,9,0.0,2.0,0,0,0
2017,8,Azerbaijan Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,32,195,5,2,10.0,18.0,0,1,0
2017,8,Azerbaijan Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,27,84,2,5,18.0,10.0,1,0,1
2017,8,Azerbaijan Grand Prix,Red Bull,Daniel Ricciardo,Max Verstappen,27,116,,,,,,0,
2017,8,Azerbaijan Grand Prix,Red Bull,Max Verstappen,Daniel Ricciardo,19,47,,,,,,1,
2017,8,Azerbaijan Grand Prix,Sauber,Marcus Ericsson,Pascal Wehrlein,26,63,11,10,0.0,1.0,0,0,1
2017,8,Azerbaijan Grand Prix,Sauber,Pascal Wehrlein,Marcus Ericsson,22,26,10,11,1.0,0.0,1,1,1
2017,8,Azerbaijan Grand Prix,Toro Rosso,Carlos Sainz,Daniil Kvyat,22,47,,,,,,0,
2017,8,Azerbaijan Grand Prix,Toro Rosso,Daniil Kvyat,Carlos Sainz,23,64,,,,,,1,
2017,8,Azerbaijan Grand Prix,Williams,Felipe Massa,Lance Stroll,36,257,,,,,,0,
2017,8,Azerbaijan Grand Prix,Williams,Lance Stroll,Felipe Massa,18,7,,,,,,1,
2017,9,Austrian Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,37,260,5,2,10.0,18.0,0,0,0
2017,9,Austrian Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,30,186,2,5,18.0,10.0,1,1,1
2017,9,Austrian Grand Prix,Force India,Esteban Ocon,Sergio Pérez,20,17,8,7,4.0,6.0,0,0,1
2017,9,Austrian Grand Prix,Force India,Sergio Pérez,Esteban Ocon,27,122,7,8,6.0,4.0,1,1,1
2017,9,Austrian Grand Prix,Haas F1 Team,Kevin Magnussen,Romain Grosjean,24,48,,,,,,0,
2017,9,Austrian Grand Prix,Haas F1 Team,Romain Grosjean,Kevin Magnussen,31,110,,,,,,1,
2017,9,Austrian Grand Prix,McLaren,Fernando Alonso,Stoffel Vandoorne,35,279,,,,,,1,
2017,9,Austrian Grand Prix,McLaren,Stoffel Vandoorne,Fernando Alonso,25,9,,,,,,0,
2017,9,Austrian Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,32,196,4,1,12.0,25.0,0,0,0
2017,9,Austrian Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,27,85,1,4,25.0,12.0,1,1,1
2017,9,Austrian Grand Prix,Red Bull,Daniel Ricciardo,Max Verstappen,28,117,,,,,,1,
2017,9,Austrian Grand Prix,Red Bull,Max Verstappen,Daniel Ricciardo,19,48,,,,,,0,
2017,9,Austrian Grand Prix,Renault,Jolyon Palmer,Nico Hülkenberg,26,28,11,13,0.0,0.0,1,0,1
2017,9,Austrian Grand Prix,Renault,Nico Hülkenberg,Jolyon Palmer,29,123,13,11,0.0,0.0,0,1,0
2017,9,Austrian Grand Prix,Sauber,Marcus Ericsson,Pascal Wehrlein,26,64,15,14,0.0,0.0,0,1,1
2017,9,Austrian Grand Prix,Sauber,Pascal Wehrlein,Marcus Ericsson,22,27,14,15,0.0,0.0,1,0,1
2017,9,Austrian Grand Prix,Toro Rosso,Carlos Sainz,Daniil Kvyat,22,48,,,,,,1,
2017,9,Austrian Grand Prix,Toro Rosso,Daniil Kvyat,Carlos Sainz,23,65,,,,,,0,
2017,9,Austrian Grand Prix,Williams,Felipe Massa,Lance Stroll,36,258,9,10,2.0,1.0,1,1,1
2017,9,Austrian Grand Prix,Williams,Lance Stroll,Felipe Massa,18,8,10,9,1.0,2.0,0,0,1
2017,10,British Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,37,261,3,7,15.0,6.0,1,1,1
2017,10,British Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,30,187,7,3,6.0,15.0,0,0,0
2017,10,British Grand Prix,Force India,Esteban Ocon,Sergio Pérez,20,18,8,9,4.0,2.0,1,0,1
2017,10,British Grand Prix,Force India,Sergio Pérez,Esteban Ocon,27,123,9,8,2.0,4.0,0,1,1
2017,10,British Grand Prix,Haas F1 Team,Kevin Magnussen,Romain Grosjean,24,49,12,13,0.0,0.0,1,0,1
2017,10,British Grand Prix,Haas F1 Team,Romain Grosjean,Kevin Magnussen,31,111,13,12,0.0,0.0,0,1,1
2017,10,British Grand Prix,McLaren,Fernando Alonso,Stoffel Vandoorne,35,280,,,,,,0,
2017,10,British Grand Prix,McLaren,Stoffel Vandoorne,Fernando Alonso,25,10,,,,,,1,
2017,10,British Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,32,197,1,2,25.0,18.0,1,1,1
2017,10,British Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,27,86,2,1,18.0,25.0,0,0,1
2017,10,British Grand Prix,Red Bull,Daniel Ricciardo,Max Verstappen,28,118,5,4,10.0,12.0,0,0,1
2017,10,British Grand Prix,Red Bull,Max Verstappen,Daniel Ricciardo,19,49,4,5,12.0,10.0,1,1,1
2017,10,British Grand Prix,Renault,Jolyon Palmer,Nico Hülkenberg,26,29,,,,,,0,
2017,10,British Grand Prix,Renault,Nico Hülkenberg,Jolyon Palmer,29,124,,,,,,1,
2017,10,British Grand Prix,Sauber,Marcus Ericsson,Pascal Wehrlein,26,65,14,17,0.0,0.0,1,0,1
2017,10,British Grand Prix,Sauber,Pascal Wehrlein,Marcus Ericsson,22,28,17,14,0.0,0.0,0,1,0
2017,10,British Grand Prix,Toro Rosso,Carlos Sainz,Daniil Kvyat,22,49,,,,,,0,
2017,10,British Grand Prix,Toro Rosso,Daniil Kvyat,Carlos Sainz,23,66,,,,,,1,
2017,10,British Grand Prix,Williams,Felipe Massa,Lance Stroll,36,259,10,16,1.0,0.0,1,1,1
2017,10,British Grand Prix,Williams,Lance Stroll,Felipe Massa,18,9,16,10,0.0,1.0,0,0,0
2017,11,Hungarian Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,37,262,2,1,18.0,25.0,0,0,1
2017,11,Hungarian Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,30,188,1,2,25.0,18.0,1,1,1
2017,11,Hungarian Grand Prix,Force India,Esteban Ocon,Sergio Pérez,20,19,9,8,2.0,4.0,0,1,1
2017,11,Hungarian Grand Prix,Force India,Sergio Pérez,Esteban Ocon,27,124,8,9,4.0,2.0,1,0,1
2017,11,Hungarian Grand Prix,Haas F1 Team,Kevin Magnussen,Romain Grosjean,24,50,,,,,,0,
2017,11,Hungarian Grand Prix,Haas F1 Team,Romain Grosjean,Kevin Magnussen,31,112,,,,,,1,
2017,11,Hungarian Grand Prix,McLaren,Fernando Alonso,Stoffel Vandoorne,36,281,6,10,8.0,1.0,1,1,1
2017,11,Hungarian Grand Prix,McLaren,Stoffel Vandoorne,Fernando Alonso,25,11,10,6,1.0,8.0,0,0,0
2017,11,Hungarian Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,32,198,4,3,12.0,15.0,0,0,1
2017,11,Hungarian Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,27,87,3,4,15.0,12.0,1,1,1
2017,11,Hungarian Grand Prix,Red Bull,Daniel Ricciardo,Max Verstappen,28,119,,,,,,0,
2017,11,Hungarian Grand Prix,Red Bull,Max Verstappen,Daniel Ricciardo,19,50,,,,,,1,
2017,11,Hungarian Grand Prix,Renault,Jolyon Palmer,Nico Hülkenberg,26,30,,,,,,0,
2017,11,Hungarian Grand Prix,Renault,Nico Hülkenberg,Jolyon Palmer,29,125,,,,,,1,
2017,11,Hungarian Grand Prix,Sauber,Marcus Ericsson,Pascal Wehrlein,26,66,16,15,0.0,0.0,0,0,1
2017,11,Hungarian Grand Prix,Sauber,Pascal Wehrlein,Marcus Ericsson,22,29,15,16,0.0,0.0,1,1,1
2017,11,Hungarian Grand Prix,Toro Rosso,Carlos Sainz,Daniil Kvyat,22,50,7,11,6.0,0.0,1,1,1
2017,11,Hungarian Grand Prix,Toro Rosso,Daniil Kvyat,Carlos Sainz,23,67,11,7,0.0,6.0,0,0,0
2017,11,Hungarian Grand Prix,Williams,Lance Stroll,Paul di Resta,18,10,,,,,,1,
2017,11,Hungarian Grand Prix,Williams,Paul di Resta,Lance Stroll,31,58,,,,,,0,
2017,12,Belgian Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,37,263,4,2,12.0,18.0,0,0,0
2017,12,Belgian Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,30,189,2,4,18.0,12.0,1,1,1
2017,12,Belgian Grand Prix,Force India,Esteban Ocon,Sergio Pérez,20,20,,,,,,0,
2017,12,Belgian Grand Prix,Force India,Sergio Pérez,Esteban Ocon,27,125,,,,,,1,
2017,12,Belgian Grand Prix,Haas F1 Team,Kevin Magnussen,Romain Grosjean,24,51,15,7,0.0,6.0,0,0,0
2017,12,Belgian Grand Prix,Haas F1 Team,Romain Grosjean,Kevin Magnussen,31,113,7,15,6.0,0.0,1,1,1
2017,12,Belgian Grand Prix,McLaren,Fernando Alonso,Stoffel Vandoorne,36,282,,,,,,1,
2017,12,Belgian Grand Prix,McLaren,Stoffel Vandoorne,Fernando Alonso,25,12,,,,,,0,
2017,12,Belgian Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,32,199,1,5,25.0,10.0,1,1,1
2017,12,Belgian Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,27,88,5,1,10.0,25.0,0,0,0
2017,12,Belgian Grand Prix,Red Bull,Daniel Ricciardo,Max Verstappen,28,120,,,,,,0,
2017,12,Belgian Grand Prix,Red Bull,Max Verstappen,Daniel Ricciardo,19,51,,,,,,1,
2017,12,Belgian Grand Prix,Renault,Jolyon Palmer,Nico Hülkenberg,26,31,13,6,0.0,8.0,0,0,0
2017,12,Belgian Grand Prix,Renault,Nico Hülkenberg,Jolyon Palmer,30,126,6,13,8.0,0.0,1,1,1
2017,12,Belgian Grand Prix,Sauber,Marcus Ericsson,Pascal Wehrlein,26,67,,,,,,1,
2017,12,Belgian Grand Prix,Sauber,Pascal Wehrlein,Marcus Ericsson,22,30,,,,,,0,
2017,12,Belgian Grand Prix,Toro Rosso,Carlos Sainz,Daniil Kvyat,22,51,10,12,1.0,0.0,1,1,1
2017,12,Belgian Grand Prix,Toro Rosso,Daniil Kvyat,Carlos Sainz,23,68,12,10,0.0,1.0,0,0,0
2017,12,Belgian Grand Prix,Williams,Felipe Massa,Lance Stroll,36,260,8,11,4.0,0.0,1,1,1
2017,12,Belgian Grand Prix,Williams,Lance Stroll,Felipe Massa,18,11,11,8,0.0,4.0,0,0,0
2017,13,Italian Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,37,264,5,3,10.0,15.0,0,1,0
2017,13,Italian Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,30,190,3,5,15.0,10.0,1,0,1
2017,13,Italian Grand Prix,Force India,Esteban Ocon,Sergio Pérez,20,21,6,9,8.0,2.0,1,1,1
2017,13,Italian Grand Prix,Force India,Sergio Pérez,Esteban Ocon,27,126,9,6,2.0,8.0,0,0,0
2017,13,Italian Grand Prix,Haas F1 Team,Kevin Magnussen,Romain Grosjean,24,52,11,15,0.0,0.0,1,1,1
2017,13,Italian Grand Prix,Haas F1 Team,Romain Grosjean,Kevin Magnussen,31,114,15,11,0.0,0.0,0,0,0
2017,13,Italian Grand Prix,McLaren,Fernando Alonso,Stoffel Vandoorne,36,283,,,,,,0,
2017,13,Italian Grand Prix,McLaren,Stoffel Vandoorne,Fernando Alonso,25,13,,,,,,1,
2017,13,Italian Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,32,200,1,2,25.0,18.0,1,1,1
2017,13,Italian Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,28,89,2,1,18.0,25.0,0,0,1
2017,13,Italian Grand Prix,Red Bull,Daniel Ricciardo,Max Verstappen,28,121,4,10,12.0,1.0,1,0,1
2017,13,Italian Grand Prix,Red Bull,Max Verstappen,Daniel Ricciardo,19,52,10,4,1.0,12.0,0,1,0
2017,13,Italian Grand Prix,Renault,Jolyon Palmer,Nico Hülkenberg,26,32,,,,,,0,
2017,13,Italian Grand Prix,Renault,Nico Hülkenberg,Jolyon Palmer,30,127,,,,,,1,
2017,13,Italian Grand Prix,Sauber,Marcus Ericsson,Pascal Wehrlein,27,68,,,,,,1,
2017,13,Italian Grand Prix,Sauber,Pascal Wehrlein,Marcus Ericsson,22,31,,,,,,0,
2017,13,Italian Grand Prix,Toro Rosso,Carlos Sainz,Daniil Kvyat,23,52,14,12,0.0,0.0,0,0,0
2017,13,Italian Grand Prix,Toro Rosso,Daniil Kvyat,Carlos Sainz,23,69,12,14,0.0,0.0,1,1,1
2017,13,Italian Grand Prix,Williams,Felipe Massa,Lance Stroll,36,261,8,7,4.0,6.0,0,0,1
2017,13,Italian Grand Prix,Williams,Lance Stroll,Felipe Massa,18,12,7,8,6.0,4.0,1,1,1
2017,14,Singapore Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,37,265,,,,,,0,
2017,14,Singapore Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,30,191,,,,,,1,
2017,14,Singapore Grand Prix,Force India,Esteban Ocon,Sergio Pérez,21,22,10,5,1.0,10.0,0,0,0
2017,14,Singapore Grand Prix,Force India,Sergio Pérez,Esteban Ocon,27,127,5,10,10.0,1.0,1,1,1
2017,14,Singapore Grand Prix,Haas F1 Team,Kevin Magnussen,Romain Grosjean,24,53,,,,,,0,
2017,14,Singapore Grand Prix,Haas F1 Team,Romain Grosjean,Kevin Magnussen,31,115,,,,,,1,
2017,14,Singapore Grand Prix,McLaren,Fernando Alonso,Stoffel Vandoorne,36,284,,,,,,1,
2017,14,Singapore Grand Prix,McLaren,Stoffel Vandoorne,Fernando Alonso,25,14,,,,,,0,
2017,14,Singapore Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,32,201,1,3,25.0,15.0,1,1,1
2017,14,Singapore Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,28,90,3,1,15.0,25.0,0,0,0
2017,14,Singapore Grand Prix,Red Bull,Daniel Ricciardo,Max Verstappen,28,122,,,,,,0,
2017,14,Singapore Grand Prix,Red Bull,Max Verstappen,Daniel Ricciardo,19,53,,,,,,1,
2017,14,Singapore Grand Prix,Renault,Jolyon Palmer,Nico Hülkenberg,26,33,,,,,,0,
2017,14,Singapore Grand Prix,Renault,Nico Hülkenberg,Jolyon Palmer,30,128,,,,,,1,
2017,14,Singapore Grand Prix,Sauber,Marcus Ericsson,Pascal Wehrlein,27,69,,,,,,0,
2017,14,Singapore Grand Prix,Sauber,Pascal Wehrlein,Marcus Ericsson,22,32,,,,,,1,
2017,14,Singapore Grand Prix,Toro Rosso,Carlos Sainz,Daniil Kvyat,23,53,,,,,,1,
2017,14,Singapore Grand Prix,Toro Rosso,Daniil Kvyat,Carlos Sainz,23,70,,,,,,0,
2017,14,Singapore Grand Prix,Williams,Felipe Massa,Lance Stroll,36,262,11,8,0.0,4.0,0,1,0
2017,14,Singapore Grand Prix,Williams,Lance Stroll,Felipe Massa,18,13,8,11,4.0,0.0,1,0,1
2017,15,Malaysian Grand Prix,Force India,Esteban Ocon,Sergio Pérez,21,23,10,6,1.0,8.0,0,1,0
2017,15,Malaysian Grand Prix,Force India,Sergio Pérez,Esteban Ocon,27,128,6,10,8.0,1.0,1,0,1
2017,15,Malaysian Grand Prix,Haas F1 Team,Kevin Magnussen,Romain Grosjean,24,54,12,13,0.0,0.0,1,0,1
2017,15,Malaysian Grand Prix,Haas F1 Team,Romain Grosjean,Kevin Magnussen,31,116,13,12,0.0,0.0,0,1,1
2017,15,Malaysian Grand Prix,McLaren,Fernando Alonso,Stoffel Vandoorne,36,285,11,7,0.0,6.0,0,0,0
2017,15,Malaysian Grand Prix,McLaren,Stoffel Vandoorne,Fernando Alonso,25,15,7,11,6.0,0.0,1,1,1
2017,15,Malaysian Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,32,202,2,5,18.0,10.0,1,1,1
2017,15,Malaysian Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,28,91,5,2,10.0,18.0,0,0,0
2017,15,Malaysian Grand Prix,Red Bull,Daniel Ricciardo,Max Verstappen,28,123,3,1,15.0,25.0,0,0,0
2017,15,Malaysian Grand Prix,Red Bull,Max Verstappen,Daniel Ricciardo,20,54,1,3,25.0,15.0,1,1,1
2017,15,Malaysian Grand Prix,Renault,Jolyon Palmer,Nico Hülkenberg,26,34,15,16,0.0,0.0,1,0,1
2017,15,Malaysian Grand Prix,Renault,Nico Hülkenberg,Jolyon Palmer,30,129,16,15,0.0,0.0,0,1,1
2017,15,Malaysian Grand Prix,Sauber,Marcus Ericsson,Pascal Wehrlein,27,70,18,17,0.0,0.0,0,0,1
2017,15,Malaysian Grand Prix,Sauber,Pascal Wehrlein,Marcus Ericsson,22,33,17,18,0.0,0.0,1,1,1
2017,15,Malaysian Grand Prix,Toro Rosso,Carlos Sainz,Pierre Gasly,23,54,,,,,,1,
2017,15,Malaysian Grand Prix,Toro Rosso,Pierre Gasly,Carlos Sainz,21,0,,,,,,0,
2017,15,Malaysian Grand Prix,Williams,Felipe Massa,Lance Stroll,36,263,9,8,2.0,4.0,0,1,1
2017,15,Malaysian Grand Prix,Williams,Lance Stroll,Felipe Massa,18,14,8,9,4.0,2.0,1,0,1
2017,16,Japanese Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,37,267,,,,,,0,
2017,16,Japanese Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,30,193,,,,,,1,
2017,16,Japanese Grand Prix,Force India,Esteban Ocon,Sergio Pérez,21,24,6,7,8.0,6.0,1,1,1
2017,16,Japanese Grand Prix,Force India,Sergio Pérez,Esteban Ocon,27,129,7,6,6.0,8.0,0,0,1
2017,16,Japanese Grand Prix,Haas F1 Team,Kevin Magnussen,Romain Grosjean,25,55,8,9,4.0,2.0,1,1,1
2017,16,Japanese Grand Prix,Haas F1 Team,Romain Grosjean,Kevin Magnussen,31,117,9,8,2.0,4.0,0,0,1
2017,16,Japanese Grand Prix,McLaren,Fernando Alonso,Stoffel Vandoorne,36,286,11,14,0.0,0.0,1,1,1
2017,16,Japanese Grand Prix,McLaren,Stoffel Vandoorne,Fernando Alonso,25,16,14,11,0.0,0.0,0,0,0
2017,16,Japanese Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,32,203,1,4,25.0,12.0,1,1,1
2017,16,Japanese Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,28,92,4,1,12.0,25.0,0,0,0
2017,16,Japanese Grand Prix,Red Bull,Daniel Ricciardo,Max Verstappen,28,124,3,2,15.0,18.0,0,1,1
2017,16,Japanese Grand Prix,Red Bull,Max Verstappen,Daniel Ricciardo,20,55,2,3,18.0,15.0,1,0,1
2017,16,Japanese Grand Prix,Renault,Jolyon Palmer,Nico Hülkenberg,26,35,,,,,,0,
2017,16,Japanese Grand Prix,Renault,Nico Hülkenberg,Jolyon Palmer,30,130,,,,,,1,
2017,16,Japanese Grand Prix,Sauber,Marcus Ericsson,Pascal Wehrlein,27,71,,,,,,1,
2017,16,Japanese Grand Prix,Sauber,Pascal Wehrlein,Marcus Ericsson,22,34,,,,,,0,
2017,16,Japanese Grand Prix,Toro Rosso,Carlos Sainz,Pierre Gasly,23,55,,,,,,1,
2017,16,Japanese Grand Prix,Toro Rosso,Pierre Gasly,Carlos Sainz,21,1,,,,,,0,
2017,16,Japanese Grand Prix,Williams,Felipe Massa,Lance Stroll,36,264,,,,,,1,
2017,16,Japanese Grand Prix,Williams,Lance Stroll,Felipe Massa,18,15,,,,,,0,
2017,17,United States Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,38,268,3,2,15.0,18.0,0,0,1
2017,17,United States Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,30,194,2,3,18.0,15.0,1,1,1
2017,17,United States Grand Prix,Force India,Esteban Ocon,Sergio Pérez,21,25,6,8,8.0,4.0,1,1,1
2017,17,United States Grand Prix,Force India,Sergio Pérez,Esteban Ocon,27,130,8,6,4.0,8.0,0,0,0
2017,17,United States Grand Prix,Haas F1 Team,Kevin Magnussen,Romain Grosjean,25,56,16,14,0.0,0.0,0,0,0
2017,17,United States Grand Prix,Haas F1 Team,Romain Grosjean,Kevin Magnussen,31,118,14,16,0.0,0.0,1,1,1
2017,17,United States Grand Prix,McLaren,Fernando Alonso,Stoffel Vandoorne,36,287,,,,,,1,
2017,17,United States Grand Prix,McLaren,Stoffel Vandoorne,Fernando Alonso,25,17,,,,,,0,
2017,17,United States Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,32,204,1,5,25.0,10.0,1,1,1
2017,17,United States Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,28,93,5,1,10.0,25.0,0,0,0
2017,17,United States Grand Prix,Red Bull,Daniel Ricciardo,Max Verstappen,28,125,,,,,,1,
2017,17,United States Grand Prix,Red Bull,Max Verstappen,Daniel Ricciardo,20,56,,,,,,0,
2017,17,United States Grand Prix,Renault,Carlos Sainz,Nico Hülkenberg,23,56,,,,,,1,
2017,17,United States Grand Prix,Renault,Nico Hülkenberg,Carlos Sainz,30,131,,,,,,0,
2017,17,United States Grand Prix,Sauber,Marcus Ericsson,Pascal Wehrlein,27,72,,,,,,1,
2017,17,United States Grand Prix,Sauber,Pascal Wehrlein,Marcus Ericsson,23,35,,,,,,0,
2017,17,United States Grand Prix,Toro Rosso,Brendon Hartley,Daniil Kvyat,27,0,13,10,0.0,1.0,0,0,0
2017,17,United States Grand Prix,Toro Rosso,Daniil Kvyat,Brendon Hartley,23,71,10,13,1.0,0.0,1,1,1
2017,17,United States Grand Prix,Williams,Felipe Massa,Lance Stroll,36,265,9,11,2.0,0.0,1,1,1
2017,17,United States Grand Prix,Williams,Lance Stroll,Felipe Massa,18,16,11,9,0.0,2.0,0,0,0
2017,18,Mexican Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,38,269,3,4,15.0,12.0,1,0,1
2017,18,Mexican Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,30,195,4,3,12.0,15.0,0,1,1
2017,18,Mexican Grand Prix,Force India,Esteban Ocon,Sergio Pérez,21,26,5,7,10.0,6.0,1,1,1
2017,18,Mexican Grand Prix,Force India,Sergio Pérez,Esteban Ocon,27,131,7,5,6.0,10.0,0,0,0
2017,18,Mexican Grand Prix,Haas F1 Team,Kevin Magnussen,Romain Grosjean,25,57,8,15,4.0,0.0,1,1,1
2017,18,Mexican Grand Prix,Haas F1 Team,Romain Grosjean,Kevin Magnussen,31,119,15,8,0.0,4.0,0,0,0
2017,18,Mexican Grand Prix,McLaren,Fernando Alonso,Stoffel Vandoorne,36,288,10,12,1.0,0.0,1,1,1
2017,18,Mexican Grand Prix,McLaren,Stoffel Vandoorne,Fernando Alonso,25,18,12,10,0.0,1.0,0,0,0
2017,18,Mexican Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,32,205,9,2,2.0,18.0,0,1,0
2017,18,Mexican Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,28,94,2,9,18.0,2.0,1,0,1
2017,18,Mexican Grand Prix,Red Bull,Daniel Ricciardo,Max Verstappen,28,126,,,,,,0,
2017,18,Mexican Grand Prix,Red Bull,Max Verstappen,Daniel Ricciardo,20,57,,,,,,1,
2017,18,Mexican Grand Prix,Renault,Carlos Sainz,Nico Hülkenberg,23,57,,,,,,0,
2017,18,Mexican Grand Prix,Renault,Nico Hülkenberg,Carlos Sainz,30,132,,,,,,1,
2017,18,Mexican Grand Prix,Sauber,Marcus Ericsson,Pascal Wehrlein,27,73,,,,,,1,
2017,18,Mexican Grand Prix,Sauber,Pascal Wehrlein,Marcus Ericsson,23,36,,,,,,0,
2017,18,Mexican Grand Prix,Williams,Felipe Massa,Lance Stroll,36,266,11,6,0.0,8.0,0,1,0
2017,18,Mexican Grand Prix,Williams,Lance Stroll,Felipe Massa,19,17,6,11,8.0,0.0,1,0,1
2017,19,Brazilian Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,38,270,3,1,15.0,25.0,0,0,0
2017,19,Brazilian Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,30,196,1,3,25.0,15.0,1,1,1
2017,19,Brazilian Grand Prix,Force India,Esteban Ocon,Sergio Pérez,21,27,,,,,,0,
2017,19,Brazilian Grand Prix,Force India,Sergio Pérez,Esteban Ocon,27,132,,,,,,1,
2017,19,Brazilian Grand Prix,Haas F1 Team,Kevin Magnussen,Romain Grosjean,25,58,,,,,,0,
2017,19,Brazilian Grand Prix,Haas F1 Team,Romain Grosjean,Kevin Magnussen,31,120,,,,,,1,
2017,19,Brazilian Grand Prix,McLaren,Fernando Alonso,Stoffel Vandoorne,36,289,,,,,,1,
2017,19,Brazilian Grand Prix,McLaren,Stoffel Vandoorne,Fernando Alonso,25,19,,,,,,0,
2017,19,Brazilian Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,32,206,4,2,12.0,18.0,0,,0
2017,19,Brazilian Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,28,95,2,4,18.0,12.0,1,,1
2017,19,Brazilian Grand Prix,Red Bull,Daniel Ricciardo,Max Verstappen,28,127,6,5,8.0,10.0,0,0,1
2017,19,Brazilian Grand Prix,Red Bull,Max Verstappen,Daniel Ricciardo,20,58,5,6,10.0,8.0,1,1,1
2017,19,Brazilian Grand Prix,Renault,Carlos Sainz,Nico Hülkenberg,23,58,11,10,0.0,1.0,0,0,1
2017,19,Brazilian Grand Prix,Renault,Nico Hülkenberg,Carlos Sainz,30,133,10,11,1.0,0.0,1,1,1
2017,19,Brazilian Grand Prix,Sauber,Marcus Ericsson,Pascal Wehrlein,27,74,13,14,0.0,0.0,1,0,1
2017,19,Brazilian Grand Prix,Sauber,Pascal Wehrlein,Marcus Ericsson,23,37,14,13,0.0,0.0,0,1,1
2017,19,Brazilian Grand Prix,Toro Rosso,Brendon Hartley,Pierre Gasly,28,2,,,,,,1,
2017,19,Brazilian Grand Prix,Toro Rosso,Pierre Gasly,Brendon Hartley,21,3,,,,,,0,
2017,19,Brazilian Grand Prix,Williams,Felipe Massa,Lance Stroll,36,267,7,16,6.0,0.0,1,1,1
2017,19,Brazilian Grand Prix,Williams,Lance Stroll,Felipe Massa,19,18,16,7,0.0,6.0,0,0,0
2017,20,Abu Dhabi Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,38,271,4,3,12.0,15.0,0,0,1
2017,20,Abu Dhabi Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,30,197,3,4,15.0,12.0,1,1,1
2017,20,Abu Dhabi Grand Prix,Force India,Esteban Ocon,Sergio Pérez,21,28,8,7,4.0,6.0,0,0,1
2017,20,Abu Dhabi Grand Prix,Force India,Sergio Pérez,Esteban Ocon,27,133,7,8,6.0,4.0,1,1,1
2017,20,Abu Dhabi Grand Prix,Haas F1 Team,Kevin Magnussen,Romain Grosjean,25,59,13,11,0.0,0.0,0,1,0
2017,20,Abu Dhabi Grand Prix,Haas F1 Team,Romain Grosjean,Kevin Magnussen,31,121,11,13,0.0,0.0,1,0,1
2017,20,Abu Dhabi Grand Prix,McLaren,Fernando Alonso,Stoffel Vandoorne,36,290,9,12,2.0,0.0,1,1,1
2017,20,Abu Dhabi Grand Prix,McLaren,Stoffel Vandoorne,Fernando Alonso,25,20,12,9,0.0,2.0,0,0,0
2017,20,Abu Dhabi Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,32,207,2,1,18.0,25.0,0,0,1
2017,20,Abu Dhabi Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,28,96,1,2,25.0,18.0,1,1,1
2017,20,Abu Dhabi Grand Prix,Red Bull,Daniel Ricciardo,Max Verstappen,28,128,,,,,,1,
2017,20,Abu Dhabi Grand Prix,Red Bull,Max Verstappen,Daniel Ricciardo,20,59,,,,,,0,
2017,20,Abu Dhabi Grand Prix,Renault,Carlos Sainz,Nico Hülkenberg,23,59,,,,,,0,
2017,20,Abu Dhabi Grand Prix,Renault,Nico Hülkenberg,Carlos Sainz,30,134,,,,,,1,
2017,20,Abu Dhabi Grand Prix,Sauber,Marcus Ericsson,Pascal Wehrlein,27,75,17,14,0.0,0.0,0,0,0
2017,20,Abu Dhabi Grand Prix,Sauber,Pascal Wehrlein,Marcus Ericsson,23,38,14,17,0.0,0.0,1,1,1
2017,20,Abu Dhabi Grand Prix,Toro Rosso,Brendon Hartley,Pierre Gasly,28,3,15,16,0.0,0.0,1,0,1
2017,20,Abu Dhabi Grand Prix,Toro Rosso,Pierre Gasly,Brendon Hartley,21,4,16,15,0.0,0.0,0,1,1
2017,20,Abu Dhabi Grand Prix,Williams,Felipe Massa,Lance Stroll,36,268,10,18,1.0,0.0,1,1,1
2017,20,Abu Dhabi Grand Prix,Williams,Lance Stroll,Felipe Massa,19,19,18,10,0.0,1.0,0,0,0
2018,1,Australian Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,38,272,3,1,15.0,25.0,0,1,0
2018,1,Australian Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,30,198,1,3,25.0,15.0,1,0,1
2018,1,Australian Grand Prix,Force India,Esteban Ocon,Sergio Pérez,21,29,12,11,0.0,0.0,0,0,1
2018,1,Australian Grand Prix,Force India,Sergio Pérez,Esteban Ocon,28,134,11,12,0.0,0.0,1,1,1
2018,1,Australian Grand Prix,Haas F1 Team,Kevin Magnussen,Romain Grosjean,25,60,,,,,,1,
2018,1,Australian Grand Prix,Haas F1 Team,Romain Grosjean,Kevin Magnussen,31,122,,,,,,0,
2018,1,Australian Grand Prix,McLaren,Fernando Alonso,Stoffel Vandoorne,36,291,5,9,10.0,2.0,1,1,1
2018,1,Australian Grand Prix,McLaren,Stoffel Vandoorne,Fernando Alonso,25,21,9,5,2.0,10.0,0,0,0
2018,1,Australian Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,33,208,2,8,18.0,4.0,1,1,1
2018,1,Australian Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,28,97,8,2,4.0,18.0,0,0,0
2018,1,Australian Grand Prix,Red Bull,Daniel Ricciardo,Max Verstappen,28,129,4,6,12.0,8.0,1,0,1
2018,1,Australian Grand Prix,Red Bull,Max Verstappen,Daniel Ricciardo,20,60,6,4,8.0,12.0,0,1,0
2018,1,Australian Grand Prix,Renault,Carlos Sainz,Nico Hülkenberg,23,60,10,7,1.0,6.0,0,0,0
2018,1,Australian Grand Prix,Renault,Nico Hülkenberg,Carlos Sainz,30,135,7,10,6.0,1.0,1,1,1
2018,1,Australian Grand Prix,Sauber,Charles Leclerc,Marcus Ericsson,20,0,,,,,,0,
2018,1,Australian Grand Prix,Sauber,Marcus Ericsson,Charles Leclerc,27,76,,,,,,1,
2018,1,Australian Grand Prix,Toro Rosso,Brendon Hartley,Pierre Gasly,28,4,,,,,,1,
2018,1,Australian Grand Prix,Toro Rosso,Pierre Gasly,Brendon Hartley,22,5,,,,,,0,
2018,1,Australian Grand Prix,Williams,Lance Stroll,Sergey Sirotkin,19,20,,,,,,1,
2018,1,Australian Grand Prix,Williams,Sergey Sirotkin,Lance Stroll,22,0,,,,,,0,
2018,2,Bahrain Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,38,273,,,,,,0,
2018,2,Bahrain Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,30,199,,,,,,1,
2018,2,Bahrain Grand Prix,Force India,Esteban Ocon,Sergio Pérez,21,30,10,16,1.0,0.0,1,1,1
2018,2,Bahrain Grand Prix,Force India,Sergio Pérez,Esteban Ocon,28,135,16,10,0.0,1.0,0,0,0
2018,2,Bahrain Grand Prix,Haas F1 Team,Kevin Magnussen,Romain Grosjean,25,61,5,13,10.0,0.0,1,1,1
2018,2,Bahrain Grand Prix,Haas F1 Team,Romain Grosjean,Kevin Magnussen,31,123,13,5,0.0,10.0,0,0,0
2018,2,Bahrain Grand Prix,McLaren,Fernando Alonso,Stoffel Vandoorne,36,292,7,8,6.0,4.0,1,1,1
2018,2,Bahrain Grand Prix,McLaren,Stoffel Vandoorne,Fernando Alonso,26,22,8,7,4.0,6.0,0,0,1
2018,2,Bahrain Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,33,209,3,2,15.0,18.0,0,0,1
2018,2,Bahrain Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,28,98,2,3,18.0,15.0,1,1,1
2018,2,Bahrain Grand Prix,Red Bull,Daniel Ricciardo,Max Verstappen,28,130,,,,,,1,
2018,2,Bahrain Grand Prix,Red Bull,Max Verstappen,Daniel Ricciardo,20,61,,,,,,0,
2018,2,Bahrain Grand Prix,Renault,Carlos Sainz,Nico Hülkenberg,23,61,11,6,0.0,8.0,0,0,0
2018,2,Bahrain Grand Prix,Renault,Nico Hülkenberg,Carlos Sainz,30,136,6,11,8.0,0.0,1,1,1
2018,2,Bahrain Grand Prix,Sauber,Charles Leclerc,Marcus Ericsson,20,1,12,9,0.0,2.0,0,0,0
2018,2,Bahrain Grand Prix,Sauber,Marcus Ericsson,Charles Leclerc,27,77,9,12,2.0,0.0,1,1,1
2018,2,Bahrain Grand Prix,Toro Rosso,Brendon Hartley,Pierre Gasly,28,5,17,4,0.0,12.0,0,0,0
2018,2,Bahrain Grand Prix,Toro Rosso,Pierre Gasly,Brendon Hartley,22,6,4,17,12.0,0.0,1,1,1
2018,2,Bahrain Grand Prix,Williams,Lance Stroll,Sergey Sirotkin,19,21,14,15,0.0,0.0,1,0,1
2018,2,Bahrain Grand Prix,Williams,Sergey Sirotkin,Lance Stroll,22,1,15,14,0.0,0.0,0,1,1
2018,3,Chinese Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,38,274,3,8,15.0,4.0,1,0,1
2018,3,Chinese Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,30,200,8,3,4.0,15.0,0,1,0
2018,3,Chinese Grand Prix,Force India,Esteban Ocon,Sergio Pérez,21,31,11,12,0.0,0.0,1,0,1
2018,3,Chinese Grand Prix,Force India,Sergio Pérez,Esteban Ocon,28,136,12,11,0.0,0.0,0,1,1
2018,3,Chinese Grand Prix,Haas F1 Team,Kevin Magnussen,Romain Grosjean,25,62,10,17,1.0,0.0,1,0,1
2018,3,Chinese Grand Prix,Haas F1 Team,Romain Grosjean,Kevin Magnussen,31,124,17,10,0.0,1.0,0,1,0
2018,3,Chinese Grand Prix,McLaren,Fernando Alonso,Stoffel Vandoorne,36,293,7,13,6.0,0.0,1,1,1
2018,3,Chinese Grand Prix,McLaren,Stoffel Vandoorne,Fernando Alonso,26,23,13,7,0.0,6.0,0,0,0
2018,3,Chinese Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,33,210,4,2,12.0,18.0,0,0,0
2018,3,Chinese Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,28,99,2,4,18.0,12.0,1,1,1
2018,3,Chinese Grand Prix,Red Bull,Daniel Ricciardo,Max Verstappen,28,131,1,5,25.0,10.0,1,0,1
2018,3,Chinese Grand Prix,Red Bull,Max Verstappen,Daniel Ricciardo,20,62,5,1,10.0,25.0,0,1,0
2018,3,Chinese Grand Prix,Renault,Carlos Sainz,Nico Hülkenberg,23,62,9,6,2.0,8.0,0,0,0
2018,3,Chinese Grand Prix,Renault,Nico Hülkenberg,Carlos Sainz,30,137,6,9,8.0,2.0,1,1,1
2018,3,Chinese Grand Prix,Sauber,Charles Leclerc,Marcus Ericsson,20,2,19,16,0.0,0.0,0,1,0
2018,3,Chinese Grand Prix,Sauber,Marcus Ericsson,Charles Leclerc,27,78,16,19,0.0,0.0,1,0,1
2018,3,Chinese Grand Prix,Toro Rosso,Brendon Hartley,Pierre Gasly,28,6,,,,,,1,
2018,3,Chinese Grand Prix,Toro Rosso,Pierre Gasly,Brendon Hartley,22,7,,,,,,0,
2018,3,Chinese Grand Prix,Williams,Lance Stroll,Sergey Sirotkin,19,22,14,15,0.0,0.0,1,0,1
2018,3,Chinese Grand Prix,Williams,Sergey Sirotkin,Lance Stroll,22,2,15,14,0.0,0.0,0,1,1
2018,4,Azerbaijan Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,38,275,2,4,18.0,12.0,1,0,1
2018,4,Azerbaijan Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,30,201,4,2,12.0,18.0,0,1,0
2018,4,Azerbaijan Grand Prix,Force India,Esteban Ocon,Sergio Pérez,21,32,,,,,,1,
2018,4,Azerbaijan Grand Prix,Force India,Sergio Pérez,Esteban Ocon,28,137,,,,,,0,
2018,4,Azerbaijan Grand Prix,McLaren,Fernando Alonso,Stoffel Vandoorne,36,294,7,9,6.0,2.0,1,1,1
2018,4,Azerbaijan Grand Prix,McLaren,Stoffel Vandoorne,Fernando Alonso,26,24,9,7,2.0,6.0,0,0,0
2018,4,Azerbaijan Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,33,211,,,,,,1,
2018,4,Azerbaijan Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,28,100,,,,,,0,
2018,4,Azerbaijan Grand Prix,Red Bull,Daniel Ricciardo,Max Verstappen,28,132,,,,,,1,
2018,4,Azerbaijan Grand Prix,Red Bull,Max Verstappen,Daniel Ricciardo,20,63,,,,,,0,
2018,4,Azerbaijan Grand Prix,Renault,Carlos Sainz,Nico Hülkenberg,23,63,,,,,,0,
2018,4,Azerbaijan Grand Prix,Renault,Nico Hülkenberg,Carlos Sainz,30,138,,,,,,1,
2018,4,Azerbaijan Grand Prix,Sauber,Charles Leclerc,Marcus Ericsson,20,3,6,11,8.0,0.0,1,1,1
2018,4,Azerbaijan Grand Prix,Sauber,Marcus Ericsson,Charles Leclerc,27,79,11,6,0.0,8.0,0,0,0
2018,4,Azerbaijan Grand Prix,Toro Rosso,Brendon Hartley,Pierre Gasly,28,7,10,12,1.0,0.0,1,0,1
2018,4,Azerbaijan Grand Prix,Toro Rosso,Pierre Gasly,Brendon Hartley,22,8,12,10,0.0,1.0,0,1,0
2018,4,Azerbaijan Grand Prix,Williams,Lance Stroll,Sergey Sirotkin,19,23,,,,,,1,
2018,4,Azerbaijan Grand Prix,Williams,Sergey Sirotkin,Lance Stroll,22,3,,,,,,0,
2018,5,Spanish Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,38,276,,,,,,0,
2018,5,Spanish Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,30,202,,,,,,1,
2018,5,Spanish Grand Prix,Force India,Esteban Ocon,Sergio Pérez,21,33,,,,,,1,
2018,5,Spanish Grand Prix,Force India,Sergio Pérez,Esteban Ocon,28,138,,,,,,0,
2018,5,Spanish Grand Prix,Haas F1 Team,Kevin Magnussen,Romain Grosjean,25,64,,,,,,1,
2018,5,Spanish Grand Prix,Haas F1 Team,Romain Grosjean,Kevin Magnussen,32,126,,,,,,0,
2018,5,Spanish Grand Prix,McLaren,Fernando Alonso,Stoffel Vandoorne,36,295,,,,,,1,
2018,5,Spanish Grand Prix,McLaren,Stoffel Vandoorne,Fernando Alonso,26,25,,,,,,0,
2018,5,Spanish Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,33,212,1,2,25.0,18.0,1,1,1
2018,5,Spanish Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,28,101,2,1,18.0,25.0,0,0,1
2018,5,Spanish Grand Prix,Red Bull,Daniel Ricciardo,Max Verstappen,28,133,5,3,10.0,15.0,0,0,0
2018,5,Spanish Grand Prix,Red Bull,Max Verstappen,Daniel Ricciardo,20,64,3,5,15.0,10.0,1,1,1
2018,5,Spanish Grand Prix,Renault,Carlos Sainz,Nico Hülkenberg,23,64,,,,,,1,
2018,5,Spanish Grand Prix,Renault,Nico Hülkenberg,Carlos Sainz,30,139,,,,,,0,
2018,5,Spanish Grand Prix,Sauber,Charles Leclerc,Marcus Ericsson,20,4,10,13,1.0,0.0,1,1,1
2018,5,Spanish Grand Prix,Sauber,Marcus Ericsson,Charles Leclerc,27,80,13,10,0.0,1.0,0,0,0
2018,5,Spanish Grand Prix,Williams,Lance Stroll,Sergey Sirotkin,19,24,11,14,0.0,0.0,1,0,1
2018,5,Spanish Grand Prix,Williams,Sergey Sirotkin,Lance Stroll,22,4,14,11,0.0,0.0,0,1,0
2018,6,Monaco Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,38,277,4,2,12.0,18.0,0,0,0
2018,6,Monaco Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,30,203,2,4,18.0,12.0,1,1,1
2018,6,Monaco Grand Prix,Force India,Esteban Ocon,Sergio Pérez,21,34,6,12,8.0,0.0,1,1,1
2018,6,Monaco Grand Prix,Force India,Sergio Pérez,Esteban Ocon,28,139,12,6,0.0,8.0,0,0,0
2018,6,Monaco Grand Prix,Haas F1 Team,Kevin Magnussen,Romain Grosjean,25,65,13,15,0.0,0.0,1,0,1
2018,6,Monaco Grand Prix,Haas F1 Team,Romain Grosjean,Kevin Magnussen,32,127,15,13,0.0,0.0,0,1,0
2018,6,Monaco Grand Prix,McLaren,Fernando Alonso,Stoffel Vandoorne,36,296,,,,,,1,
2018,6,Monaco Grand Prix,McLaren,Stoffel Vandoorne,Fernando Alonso,26,26,,,,,,0,
2018,6,Monaco Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,33,213,3,5,15.0,10.0,1,1,1
2018,6,Monaco Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,28,102,5,3,10.0,15.0,0,0,0
2018,6,Monaco Grand Prix,Red Bull,Daniel Ricciardo,Max Verstappen,28,134,1,9,25.0,2.0,1,,1
2018,6,Monaco Grand Prix,Red Bull,Max Verstappen,Daniel Ricciardo,20,65,9,1,2.0,25.0,0,,0
2018,6,Monaco Grand Prix,Renault,Carlos Sainz,Nico Hülkenberg,23,65,10,8,1.0,4.0,0,1,0
2018,6,Monaco Grand Prix,Renault,Nico Hülkenberg,Carlos Sainz,30,140,8,10,4.0,1.0,1,0,1
2018,6,Monaco Grand Prix,Sauber,Charles Leclerc,Marcus Ericsson,20,5,,,,,,1,
2018,6,Monaco Grand Prix,Sauber,Marcus Ericsson,Charles Leclerc,27,81,,,,,,0,
2018,6,Monaco Grand Prix,Toro Rosso,Brendon Hartley,Pierre Gasly,28,9,,,,,,0,
2018,6,Monaco Grand Prix,Toro Rosso,Pierre Gasly,Brendon Hartley,22,10,,,,,,1,
2018,6,Monaco Grand Prix,Williams,Lance Stroll,Sergey Sirotkin,19,25,17,16,0.0,0.0,0,0,1
2018,6,Monaco Grand Prix,Williams,Sergey Sirotkin,Lance Stroll,22,5,16,17,0.0,0.0,1,1,1
2018,7,Canadian Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,38,278,6,1,8.0,25.0,0,0,0
2018,7,Canadian Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,30,204,1,6,25.0,8.0,1,1,1
2018,7,Canadian Grand Prix,Force India,Esteban Ocon,Sergio Pérez,21,35,9,14,2.0,0.0,1,1,1
2018,7,Canadian Grand Prix,Force India,Sergio Pérez,Esteban Ocon,28,140,14,9,0.0,2.0,0,0,0
2018,7,Canadian Grand Prix,Haas F1 Team,Kevin Magnussen,Romain Grosjean,25,66,13,12,0.0,0.0,0,,1
2018,7,Canadian Grand Prix,Haas F1 Team,Romain Grosjean,Kevin Magnussen,32,128,12,13,0.0,0.0,1,,1
2018,7,Canadian Grand Prix,McLaren,Fernando Alonso,Stoffel Vandoorne,36,297,,,,,,1,
2018,7,Canadian Grand Prix,McLaren,Stoffel Vandoorne,Fernando Alonso,26,27,,,,,,0,
2018,7,Canadian Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,33,214,5,2,10.0,18.0,0,0,0
2018,7,Canadian Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,28,103,2,5,18.0,10.0,1,1,1
2018,7,Canadian Grand Prix,Red Bull,Daniel Ricciardo,Max Verstappen,28,135,4,3,12.0,15.0,0,0,1
2018,7,Canadian Grand Prix,Red Bull,Max Verstappen,Daniel Ricciardo,20,66,3,4,15.0,12.0,1,1,1
2018,7,Canadian Grand Prix,Renault,Carlos Sainz,Nico Hülkenberg,23,66,8,7,4.0,6.0,0,0,1
2018,7,Canadian Grand Prix,Renault,Nico Hülkenberg,Carlos Sainz,30,141,7,8,6.0,4.0,1,1,1
2018,7,Canadian Grand Prix,Sauber,Charles Leclerc,Marcus Ericsson,20,6,10,15,1.0,0.0,1,1,1
2018,7,Canadian Grand Prix,Sauber,Marcus Ericsson,Charles Leclerc,27,82,15,10,0.0,1.0,0,0,0
2018,7,Canadian Grand Prix,Toro Rosso,Brendon Hartley,Pierre Gasly,28,10,,,,,,1,
2018,7,Canadian Grand Prix,Toro Rosso,Pierre Gasly,Brendon Hartley,22,11,,,,,,0,
2018,7,Canadian Grand Prix,Williams,Lance Stroll,Sergey Sirotkin,19,26,,,,,,1,
2018,7,Canadian Grand Prix,Williams,Sergey Sirotkin,Lance Stroll,22,6,,,,,,0,
2018,8,French Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,38,279,3,5,15.0,10.0,1,0,1
2018,8,French Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,30,205,5,3,10.0,15.0,0,1,0
2018,8,French Grand Prix,Force India,Esteban Ocon,Sergio Pérez,21,36,,,,,,1,
2018,8,French Grand Prix,Force India,Sergio Pérez,Esteban Ocon,28,141,,,,,,0,
2018,8,French Grand Prix,Haas F1 Team,Kevin Magnussen,Romain Grosjean,25,67,6,11,8.0,0.0,1,1,1
2018,8,French Grand Prix,Haas F1 Team,Romain Grosjean,Kevin Magnussen,32,129,11,6,0.0,8.0,0,0,0
2018,8,French Grand Prix,McLaren,Fernando Alonso,Stoffel Vandoorne,36,298,,,,,,1,
2018,8,French Grand Prix,McLaren,Stoffel Vandoorne,Fernando Alonso,26,28,,,,,,0,
2018,8,French Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,33,215,1,7,25.0,6.0,1,1,1
2018,8,French Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,28,104,7,1,6.0,25.0,0,0,0
2018,8,French Grand Prix,Red Bull,Daniel Ricciardo,Max Verstappen,28,136,4,2,12.0,18.0,0,0,0
2018,8,French Grand Prix,Red Bull,Max Verstappen,Daniel Ricciardo,20,67,2,4,18.0,12.0,1,1,1
2018,8,French Grand Prix,Renault,Carlos Sainz,Nico Hülkenberg,23,67,8,9,4.0,2.0,1,1,1
2018,8,French Grand Prix,Renault,Nico Hülkenberg,Carlos Sainz,30,142,9,8,2.0,4.0,0,0,1
2018,8,French Grand Prix,Sauber,Charles Leclerc,Marcus Ericsson,20,7,10,13,1.0,0.0,1,1,1
2018,8,French Grand Prix,Sauber,Marcus Ericsson,Charles Leclerc,27,83,13,10,0.0,1.0,0,0,0
2018,8,French Grand Prix,Toro Rosso,Brendon Hartley,Pierre Gasly,28,11,,,,,,0,
2018,8,French Grand Prix,Toro Rosso,Pierre Gasly,Brendon Hartley,22,12,,,,,,1,
2018,8,French Grand Prix,Williams,Lance Stroll,Sergey Sirotkin,19,27,,,,,,0,
2018,8,French Grand Prix,Williams,Sergey Sirotkin,Lance Stroll,22,7,,,,,,1,
2018,9,Austrian Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,38,280,2,3,18.0,15.0,1,0,1
2018,9,Austrian Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,30,206,3,2,15.0,18.0,0,1,1
2018,9,Austrian Grand Prix,Force India,Esteban Ocon,Sergio Pérez,21,37,6,7,8.0,6.0,1,1,1
2018,9,Austrian Grand Prix,Force India,Sergio Pérez,Esteban Ocon,28,142,7,6,6.0,8.0,0,0,1
2018,9,Austrian Grand Prix,Haas F1 Team,Kevin Magnussen,Romain Grosjean,25,68,5,4,10.0,12.0,0,0,1
2018,9,Austrian Grand Prix,Haas F1 Team,Romain Grosjean,Kevin Magnussen,32,130,4,5,12.0,10.0,1,1,1
2018,9,Austrian Grand Prix,McLaren,Fernando Alonso,Stoffel Vandoorne,36,299,,,,,,1,
2018,9,Austrian Grand Prix,McLaren,Stoffel Vandoorne,Fernando Alonso,26,29,,,,,,0,
2018,9,Austrian Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,33,216,,,,,,0,
2018,9,Austrian Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,28,105,,,,,,1,
2018,9,Austrian Grand Prix,Red Bull,Daniel Ricciardo,Max Verstappen,29,137,,,,,,0,
2018,9,Austrian Grand Prix,Red Bull,Max Verstappen,Daniel Ricciardo,20,68,,,,,,1,
2018,9,Austrian Grand Prix,Renault,Carlos Sainz,Nico Hülkenberg,23,68,,,,,,1,
2018,9,Austrian Grand Prix,Renault,Nico Hülkenberg,Carlos Sainz,30,143,,,,,,0,
2018,9,Austrian Grand Prix,Sauber,Charles Leclerc,Marcus Ericsson,20,8,9,10,2.0,1.0,1,1,1
2018,9,Austrian Grand Prix,Sauber,Marcus Ericsson,Charles Leclerc,27,84,10,9,1.0,2.0,0,0,1
2018,9,Austrian Grand Prix,Toro Rosso,Brendon Hartley,Pierre Gasly,28,12,,,,,,0,
2018,9,Austrian Grand Prix,Toro Rosso,Pierre Gasly,Brendon Hartley,22,13,,,,,,1,
2018,9,Austrian Grand Prix,Williams,Lance Stroll,Sergey Sirotkin,19,28,14,13,0.0,0.0,0,1,1
2018,9,Austrian Grand Prix,Williams,Sergey Sirotkin,Lance Stroll,22,8,13,14,0.0,0.0,1,0,1
2018,10,British Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,38,281,3,1,15.0,25.0,0,0,0
2018,10,British Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,31,207,1,3,25.0,15.0,1,1,1
2018,10,British Grand Prix,Force India,Esteban Ocon,Sergio Pérez,21,38,7,10,6.0,1.0,1,1,1
2018,10,British Grand Prix,Force India,Sergio Pérez,Esteban Ocon,28,143,10,7,1.0,6.0,0,0,0
2018,10,British Grand Prix,Haas F1 Team,Kevin Magnussen,Romain Grosjean,25,69,,,,,,1,
2018,10,British Grand Prix,Haas F1 Team,Romain Grosjean,Kevin Magnussen,32,131,,,,,,0,
2018,10,British Grand Prix,McLaren,Fernando Alonso,Stoffel Vandoorne,36,300,8,11,4.0,0.0,1,1,1
2018,10,British Grand Prix,McLaren,Stoffel Vandoorne,Fernando Alonso,26,30,11,8,0.0,4.0,0,0,0
2018,10,British Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,33,217,2,4,18.0,12.0,1,1,1
2018,10,British Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,28,106,4,2,12.0,18.0,0,0,0
2018,10,British Grand Prix,Red Bull,Daniel Ricciardo,Max Verstappen,29,138,,,,,,0,
2018,10,British Grand Prix,Red Bull,Max Verstappen,Daniel Ricciardo,20,69,,,,,,1,
2018,10,British Grand Prix,Renault,Carlos Sainz,Nico Hülkenberg,23,69,,,,,,0,
2018,10,British Grand Prix,Renault,Nico Hülkenberg,Carlos Sainz,30,144,,,,,,1,
2018,10,British Grand Prix,Sauber,Charles Leclerc,Marcus Ericsson,20,9,,,,,,1,
2018,10,British Grand Prix,Sauber,Marcus Ericsson,Charles Leclerc,27,85,,,,,,0,
2018,10,British Grand Prix,Williams,Lance Stroll,Sergey Sirotkin,19,29,12,14,0.0,0.0,1,,1
2018,10,British Grand Prix,Williams,Sergey Sirotkin,Lance Stroll,22,9,14,12,0.0,0.0,0,,0
2018,11,German Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,38,282,,,,,,0,
2018,11,German Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,31,208,,,,,,1,
2018,11,German Grand Prix,Force India,Esteban Ocon,Sergio Pérez,21,39,8,7,4.0,6.0,0,0,1
2018,11,German Grand Prix,Force India,Sergio Pérez,Esteban Ocon,28,144,7,8,6.0,4.0,1,1,1
2018,11,German Grand Prix,Haas F1 Team,Kevin Magnussen,Romain Grosjean,25,70,11,6,0.0,8.0,0,1,0
2018,11,German Grand Prix,Haas F1 Team,Romain Grosjean,Kevin Magnussen,32,132,6,11,8.0,0.0,1,0,1
2018,11,German Grand Prix,McLaren,Fernando Alonso,Stoffel Vandoorne,36,301,,,,,,1,
2018,11,German Grand Prix,McLaren,Stoffel Vandoorne,Fernando Alonso,26,31,,,,,,0,
2018,11,German Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,33,218,1,2,25.0,18.0,1,0,1
2018,11,German Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,28,107,2,1,18.0,25.0,0,1,1
2018,11,German Grand Prix,Red Bull,Daniel Ricciardo,Max Verstappen,29,139,,,,,,0,
2018,11,German Grand Prix,Red Bull,Max Verstappen,Daniel Ricciardo,20,70,,,,,,1,
2018,11,German Grand Prix,Renault,Carlos Sainz,Nico Hülkenberg,23,70,12,5,0.0,10.0,0,0,0
2018,11,German Grand Prix,Renault,Nico Hülkenberg,Carlos Sainz,30,145,5,12,10.0,0.0,1,1,1
2018,11,German Grand Prix,Sauber,Charles Leclerc,Marcus Ericsson,20,10,15,9,0.0,2.0,0,1,0
2018,11,German Grand Prix,Sauber,Marcus Ericsson,Charles Leclerc,27,86,9,15,2.0,0.0,1,0,1
2018,11,German Grand Prix,Toro Rosso,Brendon Hartley,Pierre Gasly,28,14,10,14,1.0,0.0,1,0,1
2018,11,German Grand Prix,Toro Rosso,Pierre Gasly,Brendon Hartley,22,15,14,10,0.0,1.0,0,1,0
2018,11,German Grand Prix,Williams,Lance Stroll,Sergey Sirotkin,19,30,,,,,,0,
2018,11,German Grand Prix,Williams,Sergey Sirotkin,Lance Stroll,22,10,,,,,,1,
2018,12,Hungarian Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,38,283,3,2,15.0,18.0,0,1,1
2018,12,Hungarian Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,31,209,2,3,18.0,15.0,1,0,1
2018,12,Hungarian Grand Prix,Force India,Esteban Ocon,Sergio Pérez,21,40,13,14,0.0,0.0,1,1,1
2018,12,Hungarian Grand Prix,Force India,Sergio Pérez,Esteban Ocon,28,145,14,13,0.0,0.0,0,0,1
2018,12,Hungarian Grand Prix,Haas F1 Team,Kevin Magnussen,Romain Grosjean,25,71,7,10,6.0,1.0,1,1,1
2018,12,Hungarian Grand Prix,Haas F1 Team,Romain Grosjean,Kevin Magnussen,32,133,10,7,1.0,6.0,0,0,0
2018,12,Hungarian Grand Prix,McLaren,Fernando Alonso,Stoffel Vandoorne,37,302,,,,,,1,
2018,12,Hungarian Grand Prix,McLaren,Stoffel Vandoorne,Fernando Alonso,26,32,,,,,,0,
2018,12,Hungarian Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,33,219,1,5,25.0,10.0,1,1,1
2018,12,Hungarian Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,28,108,5,1,10.0,25.0,0,0,0
2018,12,Hungarian Grand Prix,Red Bull,Daniel Ricciardo,Max Verstappen,29,140,,,,,,0,
2018,12,Hungarian Grand Prix,Red Bull,Max Verstappen,Daniel Ricciardo,20,71,,,,,,1,
2018,12,Hungarian Grand Prix,Renault,Carlos Sainz,Nico Hülkenberg,23,71,9,12,2.0,0.0,1,1,1
2018,12,Hungarian Grand Prix,Renault,Nico Hülkenberg,Carlos Sainz,30,146,12,9,0.0,2.0,0,0,0
2018,12,Hungarian Grand Prix,Sauber,Charles Leclerc,Marcus Ericsson,20,11,,,,,,0,
2018,12,Hungarian Grand Prix,Sauber,Marcus Ericsson,Charles Leclerc,27,87,,,,,,1,
2018,12,Hungarian Grand Prix,Toro Rosso,Brendon Hartley,Pierre Gasly,28,15,11,6,0.0,8.0,0,0,0
2018,12,Hungarian Grand Prix,Toro Rosso,Pierre Gasly,Brendon Hartley,22,16,6,11,8.0,0.0,1,1,1
2018,12,Hungarian Grand Prix,Williams,Lance Stroll,Sergey Sirotkin,19,31,17,16,0.0,0.0,0,1,1
2018,12,Hungarian Grand Prix,Williams,Sergey Sirotkin,Lance Stroll,22,11,16,17,0.0,0.0,1,0,1
2018,13,Belgian Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,38,284,,,,,,0,
2018,13,Belgian Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,31,210,,,,,,1,
2018,13,Belgian Grand Prix,Force India,Esteban Ocon,Sergio Pérez,21,41,6,5,8.0,10.0,0,1,1
2018,13,Belgian Grand Prix,Force India,Sergio Pérez,Esteban Ocon,28,146,5,6,10.0,8.0,1,0,1
2018,13,Belgian Grand Prix,Haas F1 Team,Kevin Magnussen,Romain Grosjean,25,72,8,7,4.0,6.0,0,0,1
2018,13,Belgian Grand Prix,Haas F1 Team,Romain Grosjean,Kevin Magnussen,32,134,7,8,6.0,4.0,1,1,1
2018,13,Belgian Grand Prix,McLaren,Fernando Alonso,Stoffel Vandoorne,37,303,,,,,,1,
2018,13,Belgian Grand Prix,McLaren,Stoffel Vandoorne,Fernando Alonso,26,33,,,,,,0,
2018,13,Belgian Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,33,220,2,4,18.0,12.0,1,1,1
2018,13,Belgian Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,28,109,4,2,12.0,18.0,0,0,0
2018,13,Belgian Grand Prix,Red Bull,Daniel Ricciardo,Max Verstappen,29,141,,,,,,0,
2018,13,Belgian Grand Prix,Red Bull,Max Verstappen,Daniel Ricciardo,20,72,,,,,,1,
2018,13,Belgian Grand Prix,Renault,Carlos Sainz,Nico Hülkenberg,23,72,,,,,,0,
2018,13,Belgian Grand Prix,Renault,Nico Hülkenberg,Carlos Sainz,31,147,,,,,,1,
2018,13,Belgian Grand Prix,Sauber,Charles Leclerc,Marcus Ericsson,20,12,,,,,,1,
2018,13,Belgian Grand Prix,Sauber,Marcus Ericsson,Charles Leclerc,27,88,,,,,,0,
2018,13,Belgian Grand Prix,Toro Rosso,Brendon Hartley,Pierre Gasly,28,16,14,9,0.0,2.0,0,0,0
2018,13,Belgian Grand Prix,Toro Rosso,Pierre Gasly,Brendon Hartley,22,17,9,14,2.0,0.0,1,1,1
2018,13,Belgian Grand Prix,Williams,Lance Stroll,Sergey Sirotkin,19,32,13,12,0.0,0.0,0,0,1
2018,13,Belgian Grand Prix,Williams,Sergey Sirotkin,Lance Stroll,22,12,12,13,0.0,0.0,1,1,1
2018,14,Italian Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,38,285,2,4,18.0,12.0,1,1,1
2018,14,Italian Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,31,211,4,2,12.0,18.0,0,0,0
2018,14,Italian Grand Prix,Force India,Esteban Ocon,Sergio Pérez,21,42,6,7,8.0,6.0,1,1,1
2018,14,Italian Grand Prix,Force India,Sergio Pérez,Esteban Ocon,28,147,7,6,6.0,8.0,0,0,1
2018,14,Italian Grand Prix,Haas F1 Team,Kevin Magnussen,Romain Grosjean,25,73,,,,,,0,
2018,14,Italian Grand Prix,Haas F1 Team,Romain Grosjean,Kevin Magnussen,32,135,,,,,,1,
2018,14,Italian Grand Prix,McLaren,Fernando Alonso,Stoffel Vandoorne,37,304,,,,,,1,
2018,14,Italian Grand Prix,McLaren,Stoffel Vandoorne,Fernando Alonso,26,34,,,,,,0,
2018,14,Italian Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,33,221,1,3,25.0,15.0,1,1,1
2018,14,Italian Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,29,110,3,1,15.0,25.0,0,0,0
2018,14,Italian Grand Prix,Red Bull,Daniel Ricciardo,Max Verstappen,29,142,,,,,,0,
2018,14,Italian Grand Prix,Red Bull,Max Verstappen,Daniel Ricciardo,20,73,,,,,,1,
2018,14,Italian Grand Prix,Renault,Carlos Sainz,Nico Hülkenberg,24,73,8,13,4.0,0.0,1,1,1
2018,14,Italian Grand Prix,Renault,Nico Hülkenberg,Carlos Sainz,31,148,13,8,0.0,4.0,0,0,0
2018,14,Italian Grand Prix,Sauber,Charles Leclerc,Marcus Ericsson,20,13,11,15,0.0,0.0,1,1,1
2018,14,Italian Grand Prix,Sauber,Marcus Ericsson,Charles Leclerc,28,89,15,11,0.0,0.0,0,0,0
2018,14,Italian Grand Prix,Toro Rosso,Brendon Hartley,Pierre Gasly,28,17,,,,,,0,
2018,14,Italian Grand Prix,Toro Rosso,Pierre Gasly,Brendon Hartley,22,18,,,,,,1,
2018,14,Italian Grand Prix,Williams,Lance Stroll,Sergey Sirotkin,19,33,9,10,2.0,1.0,1,1,1
2018,14,Italian Grand Prix,Williams,Sergey Sirotkin,Lance Stroll,23,13,10,9,1.0,2.0,0,0,1
2018,15,Singapore Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,38,286,5,3,10.0,15.0,0,0,0
2018,15,Singapore Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,31,212,3,5,15.0,10.0,1,1,1
2018,15,Singapore Grand Prix,Force India,Esteban Ocon,Sergio Pérez,21,43,,,,,,0,
2018,15,Singapore Grand Prix,Force India,Sergio Pérez,Esteban Ocon,28,148,,,,,,1,
2018,15,Singapore Grand Prix,Haas F1 Team,Kevin Magnussen,Romain Grosjean,25,74,18,15,0.0,0.0,0,0,0
2018,15,Singapore Grand Prix,Haas F1 Team,Romain Grosjean,Kevin Magnussen,32,136,15,18,0.0,0.0,1,1,1
2018,15,Singapore Grand Prix,McLaren,Fernando Alonso,Stoffel Vandoorne,37,305,7,12,6.0,0.0,1,1,1
2018,15,Singapore Grand Prix,McLaren,Stoffel Vandoorne,Fernando Alonso,26,35,12,7,0.0,6.0,0,0,0
2018,15,Singapore Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,33,222,1,4,25.0,12.0,1,1,1
2018,15,Singapore Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,29,111,4,1,12.0,25.0,0,0,0
2018,15,Singapore Grand Prix,Red Bull,Daniel Ricciardo,Max Verstappen,29,143,6,2,8.0,18.0,0,0,0
2018,15,Singapore Grand Prix,Red Bull,Max Verstappen,Daniel Ricciardo,20,74,2,6,18.0,8.0,1,1,1
2018,15,Singapore Grand Prix,Renault,Carlos Sainz,Nico Hülkenberg,24,74,8,10,4.0,1.0,1,0,1
2018,15,Singapore Grand Prix,Renault,Nico Hülkenberg,Carlos Sainz,31,149,10,8,1.0,4.0,0,1,0
2018,15,Singapore Grand Prix,Sauber,Charles Leclerc,Marcus Ericsson,20,14,9,11,2.0,0.0,1,1,1
2018,15,Singapore Grand Prix,Sauber,Marcus Ericsson,Charles Leclerc,28,90,11,9,0.0,2.0,0,0,0
2018,15,Singapore Grand Prix,Toro Rosso,Brendon Hartley,Pierre Gasly,28,18,17,13,0.0,0.0,0,0,0
2018,15,Singapore Grand Prix,Toro Rosso,Pierre Gasly,Brendon Hartley,22,19,13,17,0.0,0.0,1,1,1
2018,15,Singapore Grand Prix,Williams,Lance Stroll,Sergey Sirotkin,19,34,14,19,0.0,0.0,1,0,1
2018,15,Singapore Grand Prix,Williams,Sergey Sirotkin,Lance Stroll,23,14,19,14,0.0,0.0,0,1,0
2018,16,Russian Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,38,287,4,3,12.0,15.0,0,0,1
2018,16,Russian Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,31,213,3,4,15.0,12.0,1,1,1
2018,16,Russian Grand Prix,Force India,Esteban Ocon,Sergio Pérez,22,44,9,10,2.0,1.0,1,1,1
2018,16,Russian Grand Prix,Force India,Sergio Pérez,Esteban Ocon,28,149,10,9,1.0,2.0,0,0,1
2018,16,Russian Grand Prix,Haas F1 Team,Kevin Magnussen,Romain Grosjean,25,75,8,11,4.0,0.0,1,1,1
2018,16,Russian Grand Prix,Haas F1 Team,Romain Grosjean,Kevin Magnussen,32,137,11,8,0.0,4.0,0,0,0
2018,16,Russian Grand Prix,McLaren,Fernando Alonso,Stoffel Vandoorne,37,306,14,16,0.0,0.0,1,1,1
2018,16,Russian Grand Prix,McLaren,Stoffel Vandoorne,Fernando Alonso,26,36,16,14,0.0,0.0,0,0,0
2018,16,Russian Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,33,223,1,2,25.0,18.0,1,0,1
2018,16,Russian Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,29,112,2,1,18.0,25.0,0,1,1
2018,16,Russian Grand Prix,Red Bull,Daniel Ricciardo,Max Verstappen,29,144,6,5,8.0,10.0,0,0,1
2018,16,Russian Grand Prix,Red Bull,Max Verstappen,Daniel Ricciardo,21,75,5,6,10.0,8.0,1,1,1
2018,16,Russian Grand Prix,Renault,Carlos Sainz,Nico Hülkenberg,24,75,17,12,0.0,0.0,0,1,0
2018,16,Russian Grand Prix,Renault,Nico Hülkenberg,Carlos Sainz,31,150,12,17,0.0,0.0,1,0,1
2018,16,Russian Grand Prix,Sauber,Charles Leclerc,Marcus Ericsson,20,15,7,13,6.0,0.0,1,1,1
2018,16,Russian Grand Prix,Sauber,Marcus Ericsson,Charles Leclerc,28,91,13,7,0.0,6.0,0,0,0
2018,16,Russian Grand Prix,Toro Rosso,Brendon Hartley,Pierre Gasly,28,19,,,,,,0,
2018,16,Russian Grand Prix,Toro Rosso,Pierre Gasly,Brendon Hartley,22,20,,,,,,1,
2018,16,Russian Grand Prix,Williams,Lance Stroll,Sergey Sirotkin,19,35,15,18,0.0,0.0,1,0,1
2018,16,Russian Grand Prix,Williams,Sergey Sirotkin,Lance Stroll,23,15,18,15,0.0,0.0,0,1,0
2018,17,Japanese Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,38,288,5,6,10.0,8.0,1,1,1
2018,17,Japanese Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,31,214,6,5,8.0,10.0,0,0,1
2018,17,Japanese Grand Prix,Force India,Esteban Ocon,Sergio Pérez,22,45,9,7,2.0,6.0,0,1,0
2018,17,Japanese Grand Prix,Force India,Sergio Pérez,Esteban Ocon,28,150,7,9,6.0,2.0,1,0,1
2018,17,Japanese Grand Prix,Haas F1 Team,Kevin Magnussen,Romain Grosjean,26,76,,,,,,0,
2018,17,Japanese Grand Prix,Haas F1 Team,Romain Grosjean,Kevin Magnussen,32,138,,,,,,1,
2018,17,Japanese Grand Prix,McLaren,Fernando Alonso,Stoffel Vandoorne,37,307,14,15,0.0,0.0,1,1,1
2018,17,Japanese Grand Prix,McLaren,Stoffel Vandoorne,Fernando Alonso,26,37,15,14,0.0,0.0,0,0,1
2018,17,Japanese Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,33,224,1,2,25.0,18.0,1,1,1
2018,17,Japanese Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,29,113,2,1,18.0,25.0,0,0,1
2018,17,Japanese Grand Prix,Red Bull,Daniel Ricciardo,Max Verstappen,29,145,4,3,12.0,15.0,0,0,1
2018,17,Japanese Grand Prix,Red Bull,Max Verstappen,Daniel Ricciardo,21,76,3,4,15.0,12.0,1,1,1
2018,17,Japanese Grand Prix,Renault,Carlos Sainz,Nico Hülkenberg,24,76,,,,,,1,
2018,17,Japanese Grand Prix,Renault,Nico Hülkenberg,Carlos Sainz,31,151,,,,,,0,
2018,17,Japanese Grand Prix,Sauber,Charles Leclerc,Marcus Ericsson,20,16,,,,,,1,
2018,17,Japanese Grand Prix,Sauber,Marcus Ericsson,Charles Leclerc,28,92,,,,,,0,
2018,17,Japanese Grand Prix,Toro Rosso,Brendon Hartley,Pierre Gasly,28,20,13,11,0.0,0.0,0,1,0
2018,17,Japanese Grand Prix,Toro Rosso,Pierre Gasly,Brendon Hartley,22,21,11,13,0.0,0.0,1,0,1
2018,17,Japanese Grand Prix,Williams,Lance Stroll,Sergey Sirotkin,19,36,17,16,0.0,0.0,0,1,1
2018,17,Japanese Grand Prix,Williams,Sergey Sirotkin,Lance Stroll,23,16,16,17,0.0,0.0,1,0,1
2018,18,United States Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,39,289,1,4,25.0,12.0,1,0,1
2018,18,United States Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,31,215,4,1,12.0,25.0,0,1,0
2018,18,United States Grand Prix,Force India,Esteban Ocon,Sergio Pérez,22,46,,,,,,1,
2018,18,United States Grand Prix,Force India,Sergio Pérez,Esteban Ocon,28,151,,,,,,0,
2018,18,United States Grand Prix,Haas F1 Team,Kevin Magnussen,Romain Grosjean,26,77,,,,,,0,
2018,18,United States Grand Prix,Haas F1 Team,Romain Grosjean,Kevin Magnussen,32,139,,,,,,1,
2018,18,United States Grand Prix,McLaren,Fernando Alonso,Stoffel Vandoorne,37,308,,,,,,1,
2018,18,United States Grand Prix,McLaren,Stoffel Vandoorne,Fernando Alonso,26,38,,,,,,0,
2018,18,United States Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,33,225,3,5,15.0,10.0,1,1,1
2018,18,United States Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,29,114,5,3,10.0,15.0,0,0,0
2018,18,United States Grand Prix,Red Bull,Daniel Ricciardo,Max Verstappen,29,146,,,,,,1,
2018,18,United States Grand Prix,Red Bull,Max Verstappen,Daniel Ricciardo,21,77,,,,,,0,
2018,18,United States Grand Prix,Renault,Carlos Sainz,Nico Hülkenberg,24,77,7,6,6.0,8.0,0,0,1
2018,18,United States Grand Prix,Renault,Nico Hülkenberg,Carlos Sainz,31,152,6,7,8.0,6.0,1,1,1
2018,18,United States Grand Prix,Sauber,Charles Leclerc,Marcus Ericsson,21,17,,,,,,1,
2018,18,United States Grand Prix,Sauber,Marcus Ericsson,Charles Leclerc,28,93,,,,,,0,
2018,18,United States Grand Prix,Toro Rosso,Brendon Hartley,Pierre Gasly,28,21,9,12,2.0,0.0,1,0,1
2018,18,United States Grand Prix,Toro Rosso,Pierre Gasly,Brendon Hartley,22,22,12,9,0.0,2.0,0,1,0
2018,18,United States Grand Prix,Williams,Lance Stroll,Sergey Sirotkin,19,37,14,13,0.0,0.0,0,0,1
2018,18,United States Grand Prix,Williams,Sergey Sirotkin,Lance Stroll,23,17,13,14,0.0,0.0,1,1,1
2018,19,Mexican Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,39,290,3,2,15.0,18.0,0,0,1
2018,19,Mexican Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,31,216,2,3,18.0,15.0,1,1,1
2018,19,Mexican Grand Prix,Force India,Esteban Ocon,Sergio Pérez,22,47,,,,,,1,
2018,19,Mexican Grand Prix,Force India,Sergio Pérez,Esteban Ocon,28,152,,,,,,0,
2018,19,Mexican Grand Prix,Haas F1 Team,Kevin Magnussen,Romain Grosjean,26,78,15,16,0.0,0.0,1,0,1
2018,19,Mexican Grand Prix,Haas F1 Team,Romain Grosjean,Kevin Magnussen,32,140,16,15,0.0,0.0,0,1,1
2018,19,Mexican Grand Prix,McLaren,Fernando Alonso,Stoffel Vandoorne,37,309,,,,,,1,
2018,19,Mexican Grand Prix,McLaren,Stoffel Vandoorne,Fernando Alonso,26,39,,,,,,0,
2018,19,Mexican Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,33,226,4,5,12.0,10.0,1,1,1
2018,19,Mexican Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,29,115,5,4,10.0,12.0,0,0,1
2018,19,Mexican Grand Prix,Red Bull,Daniel Ricciardo,Max Verstappen,29,147,,,,,,1,
2018,19,Mexican Grand Prix,Red Bull,Max Verstappen,Daniel Ricciardo,21,78,,,,,,0,
2018,19,Mexican Grand Prix,Renault,Carlos Sainz,Nico Hülkenberg,24,78,,,,,,0,
2018,19,Mexican Grand Prix,Renault,Nico Hülkenberg,Carlos Sainz,31,153,,,,,,1,
2018,19,Mexican Grand Prix,Sauber,Charles Leclerc,Marcus Ericsson,21,18,7,9,6.0,2.0,1,1,1
2018,19,Mexican Grand Prix,Sauber,Marcus Ericsson,Charles Leclerc,28,94,9,7,2.0,6.0,0,0,0
2018,19,Mexican Grand Prix,Toro Rosso,Brendon Hartley,Pierre Gasly,28,22,14,10,0.0,1.0,0,1,0
2018,19,Mexican Grand Prix,Toro Rosso,Pierre Gasly,Brendon Hartley,22,23,10,14,1.0,0.0,1,0,1
2018,19,Mexican Grand Prix,Williams,Lance Stroll,Sergey Sirotkin,19,38,12,13,0.0,0.0,1,1,1
2018,19,Mexican Grand Prix,Williams,Sergey Sirotkin,Lance Stroll,23,18,13,12,0.0,0.0,0,0,1
2018,20,Brazilian Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,39,291,3,6,15.0,8.0,1,0,1
2018,20,Brazilian Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,31,217,6,3,8.0,15.0,0,1,0
2018,20,Brazilian Grand Prix,Force India,Esteban Ocon,Sergio Pérez,22,48,15,10,0.0,1.0,0,0,0
2018,20,Brazilian Grand Prix,Force India,Sergio Pérez,Esteban Ocon,28,153,10,15,1.0,0.0,1,1,1
2018,20,Brazilian Grand Prix,Haas F1 Team,Kevin Magnussen,Romain Grosjean,26,79,9,8,2.0,4.0,0,0,1
2018,20,Brazilian Grand Prix,Haas F1 Team,Romain Grosjean,Kevin Magnussen,32,141,8,9,4.0,2.0,1,1,1
2018,20,Brazilian Grand Prix,McLaren,Fernando Alonso,Stoffel Vandoorne,37,310,17,14,0.0,0.0,0,1,0
2018,20,Brazilian Grand Prix,McLaren,Stoffel Vandoorne,Fernando Alonso,26,40,14,17,0.0,0.0,1,0,1
2018,20,Brazilian Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,33,227,1,5,25.0,10.0,1,1,1
2018,20,Brazilian Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,29,116,5,1,10.0,25.0,0,0,0
2018,20,Brazilian Grand Prix,Red Bull,Daniel Ricciardo,Max Verstappen,29,148,4,2,12.0,18.0,0,0,0
2018,20,Brazilian Grand Prix,Red Bull,Max Verstappen,Daniel Ricciardo,21,79,2,4,18.0,12.0,1,1,1
2018,20,Brazilian Grand Prix,Renault,Carlos Sainz,Nico Hülkenberg,24,79,,,,,,0,
2018,20,Brazilian Grand Prix,Renault,Nico Hülkenberg,Carlos Sainz,31,154,,,,,,1,
2018,20,Brazilian Grand Prix,Sauber,Charles Leclerc,Marcus Ericsson,21,19,,,,,,0,
2018,20,Brazilian Grand Prix,Sauber,Marcus Ericsson,Charles Leclerc,28,95,,,,,,1,
2018,20,Brazilian Grand Prix,Toro Rosso,Brendon Hartley,Pierre Gasly,29,23,11,13,0.0,0.0,1,0,1
2018,20,Brazilian Grand Prix,Toro Rosso,Pierre Gasly,Brendon Hartley,22,24,13,11,0.0,0.0,0,1,0
2018,20,Brazilian Grand Prix,Williams,Lance Stroll,Sergey Sirotkin,20,39,18,16,0.0,0.0,0,0,0
2018,20,Brazilian Grand Prix,Williams,Sergey Sirotkin,Lance Stroll,23,19,16,18,0.0,0.0,1,1,1
2018,21,Abu Dhabi Grand Prix,Ferrari,Kimi Räikkönen,Sebastian Vettel,39,292,,,,,,0,
2018,21,Abu Dhabi Grand Prix,Ferrari,Sebastian Vettel,Kimi Räikkönen,31,218,,,,,,1,
2018,21,Abu Dhabi Grand Prix,Force India,Esteban Ocon,Sergio Pérez,22,49,,,,,,1,
2018,21,Abu Dhabi Grand Prix,Force India,Sergio Pérez,Esteban Ocon,28,154,,,,,,0,
2018,21,Abu Dhabi Grand Prix,Haas F1 Team,Kevin Magnussen,Romain Grosjean,26,80,10,9,1.0,2.0,0,0,1
2018,21,Abu Dhabi Grand Prix,Haas F1 Team,Romain Grosjean,Kevin Magnussen,32,142,9,10,2.0,1.0,1,1,1
2018,21,Abu Dhabi Grand Prix,McLaren,Fernando Alonso,Stoffel Vandoorne,37,311,11,14,0.0,0.0,1,1,1
2018,21,Abu Dhabi Grand Prix,McLaren,Stoffel Vandoorne,Fernando Alonso,26,41,14,11,0.0,0.0,0,0,0
2018,21,Abu Dhabi Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,33,228,1,5,25.0,10.0,1,1,1
2018,21,Abu Dhabi Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,29,117,5,1,10.0,25.0,0,0,0
2018,21,Abu Dhabi Grand Prix,Red Bull,Daniel Ricciardo,Max Verstappen,29,149,4,3,12.0,15.0,0,1,1
2018,21,Abu Dhabi Grand Prix,Red Bull,Max Verstappen,Daniel Ricciardo,21,80,3,4,15.0,12.0,1,0,1
2018,21,Abu Dhabi Grand Prix,Renault,Carlos Sainz,Nico Hülkenberg,24,80,,,,,,0,
2018,21,Abu Dhabi Grand Prix,Renault,Nico Hülkenberg,Carlos Sainz,31,155,,,,,,1,
2018,21,Abu Dhabi Grand Prix,Sauber,Charles Leclerc,Marcus Ericsson,21,20,,,,,,1,
2018,21,Abu Dhabi Grand Prix,Sauber,Marcus Ericsson,Charles Leclerc,28,96,,,,,,0,
2018,21,Abu Dhabi Grand Prix,Toro Rosso,Brendon Hartley,Pierre Gasly,29,24,,,,,,1,
2018,21,Abu Dhabi Grand Prix,Toro Rosso,Pierre Gasly,Brendon Hartley,22,25,,,,,,0,
2018,21,Abu Dhabi Grand Prix,Williams,Lance Stroll,Sergey Sirotkin,20,40,13,15,0.0,0.0,1,0,1
2018,21,Abu Dhabi Grand Prix,Williams,Sergey Sirotkin,Lance Stroll,23,20,15,13,0.0,0.0,0,1,0
2019,1,Australian Grand Prix,Alfa Romeo,Antonio Giovinazzi,Kimi Räikkönen,25,2,15,8,0.0,4.0,0,0,0
2019,1,Australian Grand Prix,Alfa Romeo,Kimi Räikkönen,Antonio Giovinazzi,39,293,8,15,4.0,0.0,1,1,1
2019,1,Australian Grand Prix,Ferrari,Charles Leclerc,Sebastian Vettel,21,21,5,4,10.0,12.0,0,0,1
2019,1,Australian Grand Prix,Ferrari,Sebastian Vettel,Charles Leclerc,31,219,4,5,12.0,10.0,1,1,1
2019,1,Australian Grand Prix,Haas F1 Team,Kevin Magnussen,Romain Grosjean,26,81,,,,,,0,
2019,1,Australian Grand Prix,Haas F1 Team,Romain Grosjean,Kevin Magnussen,32,143,,,,,,1,
2019,1,Australian Grand Prix,McLaren,Carlos Sainz,Lando Norris,24,81,,,,,,0,
2019,1,Australian Grand Prix,McLaren,Lando Norris,Carlos Sainz,19,0,,,,,,1,
2019,1,Australian Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,34,229,2,1,18.0,26.0,0,1,1
2019,1,Australian Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,29,118,1,2,26.0,18.0,1,0,1
2019,1,Australian Grand Prix,Racing Point,Lance Stroll,Sergio Pérez,20,41,9,13,2.0,0.0,1,0,1
2019,1,Australian Grand Prix,Racing Point,Sergio Pérez,Lance Stroll,29,155,13,9,0.0,2.0,0,1,0
2019,1,Australian Grand Prix,Red Bull,Max Verstappen,Pierre Gasly,21,81,3,11,15.0,0.0,1,1,1
2019,1,Australian Grand Prix,Red Bull,Pierre Gasly,Max Verstappen,23,26,11,3,0.0,15.0,0,0,0
2019,1,Australian Grand Prix,Renault,Daniel Ricciardo,Nico Hülkenberg,29,150,,,,,,0,
2019,1,Australian Grand Prix,Renault,Nico Hülkenberg,Daniel Ricciardo,31,156,,,,,,1,
2019,1,Australian Grand Prix,Toro Rosso,Alexander Albon,Daniil Kvyat,22,0,14,10,0.0,1.0,0,1,0
2019,1,Australian Grand Prix,Toro Rosso,Daniil Kvyat,Alexander Albon,24,72,10,14,1.0,0.0,1,0,1
2019,1,Australian Grand Prix,Williams,George Russell,Robert Kubica,21,0,16,17,0.0,0.0,1,1,1
2019,1,Australian Grand Prix,Williams,Robert Kubica,George Russell,34,76,17,16,0.0,0.0,0,0,1
2019,2,Bahrain Grand Prix,Alfa Romeo,Antonio Giovinazzi,Kimi Räikkönen,25,3,11,7,0.0,6.0,0,0,0
2019,2,Bahrain Grand Prix,Alfa Romeo,Kimi Räikkönen,Antonio Giovinazzi,39,294,7,11,6.0,0.0,1,1,1
2019,2,Bahrain Grand Prix,Ferrari,Charles Leclerc,Sebastian Vettel,21,22,3,5,16.0,10.0,1,1,1
2019,2,Bahrain Grand Prix,Ferrari,Sebastian Vettel,Charles Leclerc,31,220,5,3,10.0,16.0,0,0,0
2019,2,Bahrain Grand Prix,Haas F1 Team,Kevin Magnussen,Romain Grosjean,26,82,,,,,,1,
2019,2,Bahrain Grand Prix,Haas F1 Team,Romain Grosjean,Kevin Magnussen,32,144,,,,,,0,
2019,2,Bahrain Grand Prix,McLaren,Carlos Sainz,Lando Norris,24,82,,,,,,1,
2019,2,Bahrain Grand Prix,McLaren,Lando Norris,Carlos Sainz,19,1,,,,,,0,
2019,2,Bahrain Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,34,230,1,2,25.0,18.0,1,1,1
2019,2,Bahrain Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,29,119,2,1,18.0,25.0,0,0,1
2019,2,Bahrain Grand Prix,Racing Point,Lance Stroll,Sergio Pérez,20,42,14,10,0.0,1.0,0,0,0
2019,2,Bahrain Grand Prix,Racing Point,Sergio Pérez,Lance Stroll,29,156,10,14,1.0,0.0,1,1,1
2019,2,Bahrain Grand Prix,Red Bull,Max Verstappen,Pierre Gasly,21,82,4,8,12.0,4.0,1,1,1
2019,2,Bahrain Grand Prix,Red Bull,Pierre Gasly,Max Verstappen,23,27,8,4,4.0,12.0,0,0,0
2019,2,Bahrain Grand Prix,Renault,Daniel Ricciardo,Nico Hülkenberg,29,151,,,,,,1,
2019,2,Bahrain Grand Prix,Renault,Nico Hülkenberg,Daniel Ricciardo,31,157,,,,,,0,
2019,2,Bahrain Grand Prix,Toro Rosso,Alexander Albon,Daniil Kvyat,23,1,9,12,2.0,0.0,1,1,1
2019,2,Bahrain Grand Prix,Toro Rosso,Daniil Kvyat,Alexander Albon,24,73,12,9,0.0,2.0,0,0,0
2019,2,Bahrain Grand Prix,Williams,George Russell,Robert Kubica,21,1,15,16,0.0,0.0,1,1,1
2019,2,Bahrain Grand Prix,Williams,Robert Kubica,George Russell,34,77,16,15,0.0,0.0,0,0,1
2019,3,Chinese Grand Prix,Alfa Romeo,Antonio Giovinazzi,Kimi Räikkönen,25,4,15,9,0.0,2.0,0,,0
2019,3,Chinese Grand Prix,Alfa Romeo,Kimi Räikkönen,Antonio Giovinazzi,39,295,9,15,2.0,0.0,1,,1
2019,3,Chinese Grand Prix,Ferrari,Charles Leclerc,Sebastian Vettel,21,23,5,3,10.0,15.0,0,0,0
2019,3,Chinese Grand Prix,Ferrari,Sebastian Vettel,Charles Leclerc,31,221,3,5,15.0,10.0,1,1,1
2019,3,Chinese Grand Prix,Haas F1 Team,Kevin Magnussen,Romain Grosjean,26,83,13,11,0.0,0.0,0,1,0
2019,3,Chinese Grand Prix,Haas F1 Team,Romain Grosjean,Kevin Magnussen,32,145,11,13,0.0,0.0,1,0,1
2019,3,Chinese Grand Prix,McLaren,Carlos Sainz,Lando Norris,24,83,,,,,,1,
2019,3,Chinese Grand Prix,McLaren,Lando Norris,Carlos Sainz,19,2,,,,,,0,
2019,3,Chinese Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,34,231,1,2,25.0,18.0,1,0,1
2019,3,Chinese Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,29,120,2,1,18.0,25.0,0,1,1
2019,3,Chinese Grand Prix,Racing Point,Lance Stroll,Sergio Pérez,20,43,12,8,0.0,4.0,0,0,0
2019,3,Chinese Grand Prix,Racing Point,Sergio Pérez,Lance Stroll,29,157,8,12,4.0,0.0,1,1,1
2019,3,Chinese Grand Prix,Red Bull,Max Verstappen,Pierre Gasly,21,83,4,6,12.0,9.0,1,1,1
2019,3,Chinese Grand Prix,Red Bull,Pierre Gasly,Max Verstappen,23,28,6,4,9.0,12.0,0,0,0
2019,3,Chinese Grand Prix,Renault,Daniel Ricciardo,Nico Hülkenberg,29,152,,,,,,1,
2019,3,Chinese Grand Prix,Renault,Nico Hülkenberg,Daniel Ricciardo,31,158,,,,,,0,
2019,3,Chinese Grand Prix,Williams,George Russell,Robert Kubica,21,2,16,17,0.0,0.0,1,1,1
2019,3,Chinese Grand Prix,Williams,Robert Kubica,George Russell,34,78,17,16,0.0,0.0,0,0,1
2019,4,Azerbaijan Grand Prix,Alfa Romeo,Antonio Giovinazzi,Kimi Räikkönen,25,5,12,10,0.0,1.0,0,,0
2019,4,Azerbaijan Grand Prix,Alfa Romeo,Kimi Räikkönen,Antonio Giovinazzi,39,296,10,12,1.0,0.0,1,,1
2019,4,Azerbaijan Grand Prix,Ferrari,Charles Leclerc,Sebastian Vettel,21,24,5,3,11.0,15.0,0,0,0
2019,4,Azerbaijan Grand Prix,Ferrari,Sebastian Vettel,Charles Leclerc,31,222,3,5,15.0,11.0,1,1,1
2019,4,Azerbaijan Grand Prix,Haas F1 Team,Kevin Magnussen,Romain Grosjean,26,84,,,,,,1,
2019,4,Azerbaijan Grand Prix,Haas F1 Team,Romain Grosjean,Kevin Magnussen,33,146,,,,,,0,
2019,4,Azerbaijan Grand Prix,McLaren,Carlos Sainz,Lando Norris,24,84,7,8,6.0,4.0,1,0,1
2019,4,Azerbaijan Grand Prix,McLaren,Lando Norris,Carlos Sainz,19,3,8,7,4.0,6.0,0,1,1
2019,4,Azerbaijan Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,34,232,2,1,18.0,25.0,0,0,1
2019,4,Azerbaijan Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,29,121,1,2,25.0,18.0,1,1,1
2019,4,Azerbaijan Grand Prix,Racing Point,Lance Stroll,Sergio Pérez,20,44,9,6,2.0,8.0,0,0,0
2019,4,Azerbaijan Grand Prix,Racing Point,Sergio Pérez,Lance Stroll,29,158,6,9,8.0,2.0,1,1,1
2019,4,Azerbaijan Grand Prix,Renault,Daniel Ricciardo,Nico Hülkenberg,29,153,,,,,,1,
2019,4,Azerbaijan Grand Prix,Renault,Nico Hülkenberg,Daniel Ricciardo,31,159,,,,,,0,
2019,4,Azerbaijan Grand Prix,Toro Rosso,Alexander Albon,Daniil Kvyat,23,3,,,,,,0,
2019,4,Azerbaijan Grand Prix,Toro Rosso,Daniil Kvyat,Alexander Albon,25,75,,,,,,1,
2019,4,Azerbaijan Grand Prix,Williams,George Russell,Robert Kubica,21,3,15,16,0.0,0.0,1,1,1
2019,4,Azerbaijan Grand Prix,Williams,Robert Kubica,George Russell,34,79,16,15,0.0,0.0,0,0,1
2019,5,Spanish Grand Prix,Alfa Romeo,Antonio Giovinazzi,Kimi Räikkönen,25,6,16,14,0.0,0.0,0,0,0
2019,5,Spanish Grand Prix,Alfa Romeo,Kimi Räikkönen,Antonio Giovinazzi,39,297,14,16,0.0,0.0,1,1,1
2019,5,Spanish Grand Prix,Ferrari,Charles Leclerc,Sebastian Vettel,21,25,5,4,10.0,12.0,0,0,1
2019,5,Spanish Grand Prix,Ferrari,Sebastian Vettel,Charles Leclerc,31,223,4,5,12.0,10.0,1,1,1
2019,5,Spanish Grand Prix,Haas F1 Team,Kevin Magnussen,Romain Grosjean,26,85,7,10,6.0,1.0,1,0,1
2019,5,Spanish Grand Prix,Haas F1 Team,Romain Grosjean,Kevin Magnussen,33,147,10,7,1.0,6.0,0,1,0
2019,5,Spanish Grand Prix,McLaren,Carlos Sainz,Lando Norris,24,85,,,,,,0,
2019,5,Spanish Grand Prix,McLaren,Lando Norris,Carlos Sainz,19,4,,,,,,1,
2019,5,Spanish Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,34,233,1,2,26.0,18.0,1,0,1
2019,5,Spanish Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,29,122,2,1,18.0,26.0,0,1,1
2019,5,Spanish Grand Prix,Racing Point,Lance Stroll,Sergio Pérez,20,45,,,,,,0,
2019,5,Spanish Grand Prix,Racing Point,Sergio Pérez,Lance Stroll,29,159,,,,,,1,
2019,5,Spanish Grand Prix,Red Bull,Max Verstappen,Pierre Gasly,21,85,3,6,15.0,8.0,1,1,1
2019,5,Spanish Grand Prix,Red Bull,Pierre Gasly,Max Verstappen,23,30,6,3,8.0,15.0,0,0,0
2019,5,Spanish Grand Prix,Renault,Daniel Ricciardo,Nico Hülkenberg,29,154,12,13,0.0,0.0,1,1,1
2019,5,Spanish Grand Prix,Renault,Nico Hülkenberg,Daniel Ricciardo,31,160,13,12,0.0,0.0,0,0,1
2019,5,Spanish Grand Prix,Toro Rosso,Alexander Albon,Daniil Kvyat,23,4,11,9,0.0,2.0,0,0,0
2019,5,Spanish Grand Prix,Toro Rosso,Daniil Kvyat,Alexander Albon,25,76,9,11,2.0,0.0,1,1,1
2019,5,Spanish Grand Prix,Williams,George Russell,Robert Kubica,21,4,17,18,0.0,0.0,1,1,1
2019,5,Spanish Grand Prix,Williams,Robert Kubica,George Russell,34,80,18,17,0.0,0.0,0,0,1
2019,6,Monaco Grand Prix,Alfa Romeo,Antonio Giovinazzi,Kimi Räikkönen,25,7,19,17,0.0,0.0,0,0,0
2019,6,Monaco Grand Prix,Alfa Romeo,Kimi Räikkönen,Antonio Giovinazzi,39,298,17,19,0.0,0.0,1,1,1
2019,6,Monaco Grand Prix,Ferrari,Charles Leclerc,Sebastian Vettel,21,26,,,,,,0,
2019,6,Monaco Grand Prix,Ferrari,Sebastian Vettel,Charles Leclerc,31,224,,,,,,1,
2019,6,Monaco Grand Prix,Haas F1 Team,Kevin Magnussen,Romain Grosjean,26,86,14,10,0.0,1.0,0,1,0
2019,6,Monaco Grand Prix,Haas F1 Team,Romain Grosjean,Kevin Magnussen,33,148,10,14,1.0,0.0,1,0,1
2019,6,Monaco Grand Prix,McLaren,Carlos Sainz,Lando Norris,24,86,6,11,8.0,0.0,1,1,1
2019,6,Monaco Grand Prix,McLaren,Lando Norris,Carlos Sainz,19,5,11,6,0.0,8.0,0,0,0
2019,6,Monaco Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,34,234,1,3,25.0,15.0,1,1,1
2019,6,Monaco Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,29,123,3,1,15.0,25.0,0,0,0
2019,6,Monaco Grand Prix,Racing Point,Lance Stroll,Sergio Pérez,20,46,16,12,0.0,0.0,0,0,0
2019,6,Monaco Grand Prix,Racing Point,Sergio Pérez,Lance Stroll,29,160,12,16,0.0,0.0,1,1,1
2019,6,Monaco Grand Prix,Red Bull,Max Verstappen,Pierre Gasly,21,86,4,5,12.0,11.0,1,1,1
2019,6,Monaco Grand Prix,Red Bull,Pierre Gasly,Max Verstappen,23,31,5,4,11.0,12.0,0,0,1
2019,6,Monaco Grand Prix,Renault,Daniel Ricciardo,Nico Hülkenberg,29,155,9,13,2.0,0.0,1,1,1
2019,6,Monaco Grand Prix,Renault,Nico Hülkenberg,Daniel Ricciardo,31,161,13,9,0.0,2.0,0,0,0
2019,6,Monaco Grand Prix,Toro Rosso,Alexander Albon,Daniil Kvyat,23,5,8,7,4.0,6.0,0,0,1
2019,6,Monaco Grand Prix,Toro Rosso,Daniil Kvyat,Alexander Albon,25,77,7,8,6.0,4.0,1,1,1
2019,6,Monaco Grand Prix,Williams,George Russell,Robert Kubica,21,5,15,18,0.0,0.0,1,1,1
2019,6,Monaco Grand Prix,Williams,Robert Kubica,George Russell,34,81,18,15,0.0,0.0,0,0,0
2019,7,Canadian Grand Prix,Alfa Romeo,Antonio Giovinazzi,Kimi Räikkönen,25,8,13,15,0.0,0.0,1,1,1
2019,7,Canadian Grand Prix,Alfa Romeo,Kimi Räikkönen,Antonio Giovinazzi,39,299,15,13,0.0,0.0,0,0,0
2019,7,Canadian Grand Prix,Ferrari,Charles Leclerc,Sebastian Vettel,21,27,3,2,15.0,18.0,0,0,1
2019,7,Canadian Grand Prix,Ferrari,Sebastian Vettel,Charles Leclerc,31,225,2,3,18.0,15.0,1,1,1
2019,7,Canadian Grand Prix,Haas F1 Team,Kevin Magnussen,Romain Grosjean,26,87,17,14,0.0,0.0,0,1,0
2019,7,Canadian Grand Prix,Haas F1 Team,Romain Grosjean,Kevin Magnussen,33,149,14,17,0.0,0.0,1,0,1
2019,7,Canadian Grand Prix,McLaren,Carlos Sainz,Lando Norris,24,87,,,,,,0,
2019,7,Canadian Grand Prix,McLaren,Lando Norris,Carlos Sainz,19,6,,,,,,1,
2019,7,Canadian Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,34,235,1,4,25.0,13.0,1,1,1
2019,7,Canadian Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,29,124,4,1,13.0,25.0,0,0,0
2019,7,Canadian Grand Prix,Racing Point,Lance Stroll,Sergio Pérez,20,47,9,12,2.0,0.0,1,0,1
2019,7,Canadian Grand Prix,Racing Point,Sergio Pérez,Lance Stroll,29,161,12,9,0.0,2.0,0,1,0
2019,7,Canadian Grand Prix,Red Bull,Max Verstappen,Pierre Gasly,21,87,5,8,10.0,4.0,1,0,1
2019,7,Canadian Grand Prix,Red Bull,Pierre Gasly,Max Verstappen,23,32,8,5,4.0,10.0,0,1,0
2019,7,Canadian Grand Prix,Renault,Daniel Ricciardo,Nico Hülkenberg,29,156,6,7,8.0,6.0,1,1,1
2019,7,Canadian Grand Prix,Renault,Nico Hülkenberg,Daniel Ricciardo,31,162,7,6,6.0,8.0,0,0,1
2019,7,Canadian Grand Prix,Toro Rosso,Alexander Albon,Daniil Kvyat,23,6,,,,,,0,
2019,7,Canadian Grand Prix,Toro Rosso,Daniil Kvyat,Alexander Albon,25,78,,,,,,1,
2019,7,Canadian Grand Prix,Williams,George Russell,Robert Kubica,21,6,16,18,0.0,0.0,1,1,1
2019,7,Canadian Grand Prix,Williams,Robert Kubica,George Russell,34,82,18,16,0.0,0.0,0,0,0
2019,8,French Grand Prix,Alfa Romeo,Antonio Giovinazzi,Kimi Räikkönen,25,9,16,7,0.0,6.0,0,1,0
2019,8,French Grand Prix,Alfa Romeo,Kimi Räikkönen,Antonio Giovinazzi,39,300,7,16,6.0,0.0,1,0,1
2019,8,French Grand Prix,Ferrari,Charles Leclerc,Sebastian Vettel,21,28,3,5,15.0,11.0,1,1,1
2019,8,French Grand Prix,Ferrari,Sebastian Vettel,Charles Leclerc,31,226,5,3,11.0,15.0,0,0,0
2019,8,French Grand Prix,Haas F1 Team,Kevin Magnussen,Romain Grosjean,26,88,,,,,,1,
2019,8,French Grand Prix,Haas F1 Team,Romain Grosjean,Kevin Magnussen,33,150,,,,,,0,
2019,8,French Grand Prix,McLaren,Carlos Sainz,Lando Norris,24,88,6,9,8.0,2.0,1,0,1
2019,8,French Grand Prix,McLaren,Lando Norris,Carlos Sainz,19,7,9,6,2.0,8.0,0,1,0
2019,8,French Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,34,236,1,2,25.0,18.0,1,1,1
2019,8,French Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,29,125,2,1,18.0,25.0,0,0,1
2019,8,French Grand Prix,Racing Point,Lance Stroll,Sergio Pérez,20,48,13,12,0.0,0.0,0,0,1
2019,8,French Grand Prix,Racing Point,Sergio Pérez,Lance Stroll,29,162,12,13,0.0,0.0,1,1,1
2019,8,French Grand Prix,Red Bull,Max Verstappen,Pierre Gasly,21,88,4,10,12.0,1.0,1,1,1
2019,8,French Grand Prix,Red Bull,Pierre Gasly,Max Verstappen,23,33,10,4,1.0,12.0,0,0,0
2019,8,French Grand Prix,Renault,Daniel Ricciardo,Nico Hülkenberg,29,157,11,8,0.0,4.0,0,1,0
2019,8,French Grand Prix,Renault,Nico Hülkenberg,Daniel Ricciardo,31,163,8,11,4.0,0.0,1,0,1
2019,8,French Grand Prix,Toro Rosso,Alexander Albon,Daniil Kvyat,23,7,15,14,0.0,0.0,0,1,1
2019,8,French Grand Prix,Toro Rosso,Daniil Kvyat,Alexander Albon,25,79,14,15,0.0,0.0,1,0,1
2019,8,French Grand Prix,Williams,George Russell,Robert Kubica,21,7,19,18,0.0,0.0,0,1,1
2019,8,French Grand Prix,Williams,Robert Kubica,George Russell,34,83,18,19,0.0,0.0,1,0,1
2019,9,Austrian Grand Prix,Alfa Romeo,Antonio Giovinazzi,Kimi Räikkönen,25,10,10,9,1.0,2.0,0,0,1
2019,9,Austrian Grand Prix,Alfa Romeo,Kimi Räikkönen,Antonio Giovinazzi,39,301,9,10,2.0,1.0,1,1,1
2019,9,Austrian Grand Prix,Ferrari,Charles Leclerc,Sebastian Vettel,21,29,2,4,18.0,12.0,1,1,1
2019,9,Austrian Grand Prix,Ferrari,Sebastian Vettel,Charles Leclerc,31,227,4,2,12.0,18.0,0,0,0
2019,9,Austrian Grand Prix,Haas F1 Team,Kevin Magnussen,Romain Grosjean,26,89,19,16,0.0,0.0,0,1,0
2019,9,Austrian Grand Prix,Haas F1 Team,Romain Grosjean,Kevin Magnussen,33,151,16,19,0.0,0.0,1,0,1
2019,9,Austrian Grand Prix,McLaren,Carlos Sainz,Lando Norris,24,89,8,6,4.0,8.0,0,0,0
2019,9,Austrian Grand Prix,McLaren,Lando Norris,Carlos Sainz,19,8,6,8,8.0,4.0,1,1,1
2019,9,Austrian Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,34,237,5,3,10.0,15.0,0,1,0
2019,9,Austrian Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,29,126,3,5,15.0,10.0,1,0,1
2019,9,Austrian Grand Prix,Racing Point,Lance Stroll,Sergio Pérez,20,49,14,11,0.0,0.0,0,0,0
2019,9,Austrian Grand Prix,Racing Point,Sergio Pérez,Lance Stroll,29,163,11,14,0.0,0.0,1,1,1
2019,9,Austrian Grand Prix,Red Bull,Max Verstappen,Pierre Gasly,21,89,1,7,26.0,6.0,1,1,1
2019,9,Austrian Grand Prix,Red Bull,Pierre Gasly,Max Verstappen,23,34,7,1,6.0,26.0,0,0,0
2019,9,Austrian Grand Prix,Renault,Daniel Ricciardo,Nico Hülkenberg,29,158,12,13,0.0,0.0,1,0,1
2019,9,Austrian Grand Prix,Renault,Nico Hülkenberg,Daniel Ricciardo,31,164,13,12,0.0,0.0,0,1,1
2019,9,Austrian Grand Prix,Toro Rosso,Alexander Albon,Daniil Kvyat,23,8,15,17,0.0,0.0,1,1,1
2019,9,Austrian Grand Prix,Toro Rosso,Daniil Kvyat,Alexander Albon,25,80,17,15,0.0,0.0,0,0,0
2019,9,Austrian Grand Prix,Williams,George Russell,Robert Kubica,21,8,18,20,0.0,0.0,1,1,1
2019,9,Austrian Grand Prix,Williams,Robert Kubica,George Russell,34,84,20,18,0.0,0.0,0,0,0
2019,10,British Grand Prix,Alfa Romeo,Antonio Giovinazzi,Kimi Räikkönen,25,11,,,,,,1,
2019,10,British Grand Prix,Alfa Romeo,Kimi Räikkönen,Antonio Giovinazzi,39,302,,,,,,0,
2019,10,British Grand Prix,Ferrari,Charles Leclerc,Sebastian Vettel,21,30,3,16,15.0,0.0,1,1,1
2019,10,British Grand Prix,Ferrari,Sebastian Vettel,Charles Leclerc,32,228,16,3,0.0,15.0,0,0,0
2019,10,British Grand Prix,Haas F1 Team,Kevin Magnussen,Romain Grosjean,26,90,,,,,,0,
2019,10,British Grand Prix,Haas F1 Team,Romain Grosjean,Kevin Magnussen,33,152,,,,,,1,
2019,10,British Grand Prix,McLaren,Carlos Sainz,Lando Norris,24,90,6,11,8.0,0.0,1,0,1
2019,10,British Grand Prix,McLaren,Lando Norris,Carlos Sainz,19,9,11,6,0.0,8.0,0,1,0
2019,10,British Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,34,238,1,2,26.0,18.0,1,0,1
2019,10,British Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,29,127,2,1,18.0,26.0,0,1,1
2019,10,British Grand Prix,Racing Point,Lance Stroll,Sergio Pérez,20,50,13,17,0.0,0.0,1,0,1
2019,10,British Grand Prix,Racing Point,Sergio Pérez,Lance Stroll,29,164,17,13,0.0,0.0,0,1,0
2019,10,British Grand Prix,Red Bull,Max Verstappen,Pierre Gasly,21,90,5,4,10.0,12.0,0,1,1
2019,10,British Grand Prix,Red Bull,Pierre Gasly,Max Verstappen,23,35,4,5,12.0,10.0,1,0,1
2019,10,British Grand Prix,Renault,Daniel Ricciardo,Nico Hülkenberg,30,159,7,10,6.0,1.0,1,1,1
2019,10,British Grand Prix,Renault,Nico Hülkenberg,Daniel Ricciardo,31,165,10,7,1.0,6.0,0,0,0
2019,10,British Grand Prix,Toro Rosso,Alexander Albon,Daniil Kvyat,23,9,12,9,0.0,2.0,0,1,0
2019,10,British Grand Prix,Toro Rosso,Daniil Kvyat,Alexander Albon,25,81,9,12,2.0,0.0,1,0,1
2019,10,British Grand Prix,Williams,George Russell,Robert Kubica,21,9,14,15,0.0,0.0,1,1,1
2019,10,British Grand Prix,Williams,Robert Kubica,George Russell,34,85,15,14,0.0,0.0,0,0,1
2019,11,German Grand Prix,Alfa Romeo,Antonio Giovinazzi,Kimi Räikkönen,25,12,13,12,0.0,0.0,0,0,1
2019,11,German Grand Prix,Alfa Romeo,Kimi Räikkönen,Antonio Giovinazzi,39,303,12,13,0.0,0.0,1,1,1
2019,11,German Grand Prix,Haas F1 Team,Kevin Magnussen,Romain Grosjean,26,91,8,7,4.0,6.0,0,0,1
2019,11,German Grand Prix,Haas F1 Team,Romain Grosjean,Kevin Magnussen,33,153,7,8,6.0,4.0,1,1,1
2019,11,German Grand Prix,McLaren,Carlos Sainz,Lando Norris,24,91,,,,,,1,
2019,11,German Grand Prix,McLaren,Lando Norris,Carlos Sainz,19,10,,,,,,0,
2019,11,German Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,34,239,,,,,,1,
2019,11,German Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,29,128,,,,,,0,
2019,11,German Grand Prix,Racing Point,Lance Stroll,Sergio Pérez,20,51,,,,,,0,
2019,11,German Grand Prix,Racing Point,Sergio Pérez,Lance Stroll,29,165,,,,,,1,
2019,11,German Grand Prix,Red Bull,Max Verstappen,Pierre Gasly,21,91,,,,,,1,
2019,11,German Grand Prix,Red Bull,Pierre Gasly,Max Verstappen,23,36,,,,,,0,
2019,11,German Grand Prix,Renault,Daniel Ricciardo,Nico Hülkenberg,30,160,,,,,,0,
2019,11,German Grand Prix,Renault,Nico Hülkenberg,Daniel Ricciardo,31,166,,,,,,1,
2019,11,German Grand Prix,Toro Rosso,Alexander Albon,Daniil Kvyat,23,10,6,3,8.0,15.0,0,0,0
2019,11,German Grand Prix,Toro Rosso,Daniil Kvyat,Alexander Albon,25,82,3,6,15.0,8.0,1,1,1
2019,11,German Grand Prix,Williams,George Russell,Robert Kubica,21,10,11,10,0.0,1.0,0,1,1
2019,11,German Grand Prix,Williams,Robert Kubica,George Russell,34,86,10,11,1.0,0.0,1,0,1
2019,12,Hungarian Grand Prix,Alfa Romeo,Antonio Giovinazzi,Kimi Räikkönen,25,13,18,7,0.0,6.0,0,0,0
2019,12,Hungarian Grand Prix,Alfa Romeo,Kimi Räikkönen,Antonio Giovinazzi,39,304,7,18,6.0,0.0,1,1,1
2019,12,Hungarian Grand Prix,Ferrari,Charles Leclerc,Sebastian Vettel,21,32,4,3,12.0,15.0,0,1,1
2019,12,Hungarian Grand Prix,Ferrari,Sebastian Vettel,Charles Leclerc,32,230,3,4,15.0,12.0,1,0,1
2019,12,Hungarian Grand Prix,Haas F1 Team,Kevin Magnussen,Romain Grosjean,26,92,,,,,,0,
2019,12,Hungarian Grand Prix,Haas F1 Team,Romain Grosjean,Kevin Magnussen,33,154,,,,,,1,
2019,12,Hungarian Grand Prix,McLaren,Carlos Sainz,Lando Norris,24,92,5,9,10.0,2.0,1,0,1
2019,12,Hungarian Grand Prix,McLaren,Lando Norris,Carlos Sainz,19,11,9,5,2.0,10.0,0,1,0
2019,12,Hungarian Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,34,240,1,8,25.0,4.0,1,0,1
2019,12,Hungarian Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,29,129,8,1,4.0,25.0,0,1,0
2019,12,Hungarian Grand Prix,Racing Point,Lance Stroll,Sergio Pérez,20,52,17,11,0.0,0.0,0,0,0
2019,12,Hungarian Grand Prix,Racing Point,Sergio Pérez,Lance Stroll,29,166,11,17,0.0,0.0,1,1,1
2019,12,Hungarian Grand Prix,Red Bull,Max Verstappen,Pierre Gasly,21,92,2,6,19.0,8.0,1,1,1
2019,12,Hungarian Grand Prix,Red Bull,Pierre Gasly,Max Verstappen,23,37,6,2,8.0,19.0,0,0,0
2019,12,Hungarian Grand Prix,Renault,Daniel Ricciardo,Nico Hülkenberg,30,161,14,12,0.0,0.0,0,0,0
2019,12,Hungarian Grand Prix,Renault,Nico Hülkenberg,Daniel Ricciardo,31,167,12,14,0.0,0.0,1,1,1
2019,12,Hungarian Grand Prix,Toro Rosso,Alexander Albon,Daniil Kvyat,23,11,10,15,1.0,0.0,1,1,1
2019,12,Hungarian Grand Prix,Toro Rosso,Daniil Kvyat,Alexander Albon,25,83,15,10,0.0,1.0,0,0,0
2019,12,Hungarian Grand Prix,Williams,George Russell,Robert Kubica,21,11,16,19,0.0,0.0,1,1,1
2019,12,Hungarian Grand Prix,Williams,Robert Kubica,George Russell,34,87,19,16,0.0,0.0,0,0,0
2019,13,Belgian Grand Prix,Alfa Romeo,Antonio Giovinazzi,Kimi Räikkönen,25,14,,,,,,0,
2019,13,Belgian Grand Prix,Alfa Romeo,Kimi Räikkönen,Antonio Giovinazzi,39,305,,,,,,1,
2019,13,Belgian Grand Prix,Ferrari,Charles Leclerc,Sebastian Vettel,21,33,1,4,25.0,13.0,1,1,1
2019,13,Belgian Grand Prix,Ferrari,Sebastian Vettel,Charles Leclerc,32,231,4,1,13.0,25.0,0,0,0
2019,13,Belgian Grand Prix,Haas F1 Team,Kevin Magnussen,Romain Grosjean,26,93,12,13,0.0,0.0,1,1,1
2019,13,Belgian Grand Prix,Haas F1 Team,Romain Grosjean,Kevin Magnussen,33,155,13,12,0.0,0.0,0,0,1
2019,13,Belgian Grand Prix,McLaren,Carlos Sainz,Lando Norris,25,93,,,,,,0,
2019,13,Belgian Grand Prix,McLaren,Lando Norris,Carlos Sainz,19,12,,,,,,1,
2019,13,Belgian Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,34,241,2,3,18.0,15.0,1,1,1
2019,13,Belgian Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,30,130,3,2,15.0,18.0,0,0,1
2019,13,Belgian Grand Prix,Racing Point,Lance Stroll,Sergio Pérez,20,53,10,6,1.0,8.0,0,0,0
2019,13,Belgian Grand Prix,Racing Point,Sergio Pérez,Lance Stroll,29,167,6,10,8.0,1.0,1,1,1
2019,13,Belgian Grand Prix,Red Bull,Alexander Albon,Max Verstappen,23,12,,,,,,0,
2019,13,Belgian Grand Prix,Red Bull,Max Verstappen,Alexander Albon,21,93,,,,,,1,
2019,13,Belgian Grand Prix,Renault,Daniel Ricciardo,Nico Hülkenberg,30,162,14,8,0.0,4.0,0,1,0
2019,13,Belgian Grand Prix,Renault,Nico Hülkenberg,Daniel Ricciardo,32,168,8,14,4.0,0.0,1,0,1
2019,13,Belgian Grand Prix,Toro Rosso,Daniil Kvyat,Pierre Gasly,25,84,7,9,6.0,2.0,1,0,1
2019,13,Belgian Grand Prix,Toro Rosso,Pierre Gasly,Daniil Kvyat,23,38,9,7,2.0,6.0,0,1,0
2019,13,Belgian Grand Prix,Williams,George Russell,Robert Kubica,21,12,15,17,0.0,0.0,1,,1
2019,13,Belgian Grand Prix,Williams,Robert Kubica,George Russell,34,88,17,15,0.0,0.0,0,,0
2019,14,Italian Grand Prix,Alfa Romeo,Antonio Giovinazzi,Kimi Räikkönen,25,15,9,15,2.0,0.0,1,0,1
2019,14,Italian Grand Prix,Alfa Romeo,Kimi Räikkönen,Antonio Giovinazzi,39,306,15,9,0.0,2.0,0,1,0
2019,14,Italian Grand Prix,Ferrari,Charles Leclerc,Sebastian Vettel,21,34,1,13,25.0,0.0,1,1,1
2019,14,Italian Grand Prix,Ferrari,Sebastian Vettel,Charles Leclerc,32,232,13,1,0.0,25.0,0,0,0
2019,14,Italian Grand Prix,Haas F1 Team,Kevin Magnussen,Romain Grosjean,26,94,,,,,,1,
2019,14,Italian Grand Prix,Haas F1 Team,Romain Grosjean,Kevin Magnussen,33,156,,,,,,0,
2019,14,Italian Grand Prix,McLaren,Carlos Sainz,Lando Norris,25,94,,,,,,1,
2019,14,Italian Grand Prix,McLaren,Lando Norris,Carlos Sainz,19,13,,,,,,0,
2019,14,Italian Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,34,242,3,2,16.0,18.0,0,1,1
2019,14,Italian Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,30,131,2,3,18.0,16.0,1,0,1
2019,14,Italian Grand Prix,Racing Point,Lance Stroll,Sergio Pérez,20,54,12,7,0.0,6.0,0,1,0
2019,14,Italian Grand Prix,Racing Point,Sergio Pérez,Lance Stroll,29,168,7,12,6.0,0.0,1,0,1
2019,14,Italian Grand Prix,Red Bull,Alexander Albon,Max Verstappen,23,13,6,8,8.0,4.0,1,,1
2019,14,Italian Grand Prix,Red Bull,Max Verstappen,Alexander Albon,21,94,8,6,4.0,8.0,0,,0
2019,14,Italian Grand Prix,Renault,Daniel Ricciardo,Nico Hülkenberg,30,163,4,5,12.0,10.0,1,1,1
2019,14,Italian Grand Prix,Renault,Nico Hülkenberg,Daniel Ricciardo,32,169,5,4,10.0,12.0,0,0,1
2019,14,Italian Grand Prix,Toro Rosso,Daniil Kvyat,Pierre Gasly,25,85,,,,,,1,
2019,14,Italian Grand Prix,Toro Rosso,Pierre Gasly,Daniil Kvyat,23,39,,,,,,0,
2019,14,Italian Grand Prix,Williams,George Russell,Robert Kubica,21,13,14,17,0.0,0.0,1,1,1
2019,14,Italian Grand Prix,Williams,Robert Kubica,George Russell,34,89,17,14,0.0,0.0,0,0,0
2019,15,Singapore Grand Prix,Alfa Romeo,Antonio Giovinazzi,Kimi Räikkönen,25,16,,,,,,1,
2019,15,Singapore Grand Prix,Alfa Romeo,Kimi Räikkönen,Antonio Giovinazzi,39,307,,,,,,0,
2019,15,Singapore Grand Prix,Ferrari,Charles Leclerc,Sebastian Vettel,21,35,2,1,18.0,25.0,0,1,1
2019,15,Singapore Grand Prix,Ferrari,Sebastian Vettel,Charles Leclerc,32,233,1,2,25.0,18.0,1,0,1
2019,15,Singapore Grand Prix,Haas F1 Team,Kevin Magnussen,Romain Grosjean,26,95,17,11,0.0,0.0,0,1,0
2019,15,Singapore Grand Prix,Haas F1 Team,Romain Grosjean,Kevin Magnussen,33,157,11,17,0.0,0.0,1,0,1
2019,15,Singapore Grand Prix,McLaren,Carlos Sainz,Lando Norris,25,95,12,7,0.0,6.0,0,1,0
2019,15,Singapore Grand Prix,McLaren,Lando Norris,Carlos Sainz,19,14,7,12,6.0,0.0,1,0,1
2019,15,Singapore Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,34,243,4,5,12.0,10.0,1,1,1
2019,15,Singapore Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,30,132,5,4,10.0,12.0,0,0,1
2019,15,Singapore Grand Prix,Racing Point,Lance Stroll,Sergio Pérez,20,55,,,,,,0,
2019,15,Singapore Grand Prix,Racing Point,Sergio Pérez,Lance Stroll,29,169,,,,,,1,
2019,15,Singapore Grand Prix,Red Bull,Alexander Albon,Max Verstappen,23,14,6,3,8.0,15.0,0,0,0
2019,15,Singapore Grand Prix,Red Bull,Max Verstappen,Alexander Albon,21,95,3,6,15.0,8.0,1,1,1
2019,15,Singapore Grand Prix,Renault,Daniel Ricciardo,Nico Hülkenberg,30,164,14,9,0.0,2.0,0,,0
2019,15,Singapore Grand Prix,Renault,Nico Hülkenberg,Daniel Ricciardo,32,170,9,14,2.0,0.0,1,,1
2019,15,Singapore Grand Prix,Toro Rosso,Daniil Kvyat,Pierre Gasly,25,86,15,8,0.0,4.0,0,0,0
2019,15,Singapore Grand Prix,Toro Rosso,Pierre Gasly,Daniil Kvyat,23,40,8,15,4.0,0.0,1,1,1
2019,15,Singapore Grand Prix,Williams,George Russell,Robert Kubica,21,14,,,,,,1,
2019,15,Singapore Grand Prix,Williams,Robert Kubica,George Russell,34,90,,,,,,0,
2019,16,Russian Grand Prix,Alfa Romeo,Antonio Giovinazzi,Kimi Räikkönen,25,17,15,13,0.0,0.0,0,1,0
2019,16,Russian Grand Prix,Alfa Romeo,Kimi Räikkönen,Antonio Giovinazzi,39,308,13,15,0.0,0.0,1,0,1
2019,16,Russian Grand Prix,Ferrari,Charles Leclerc,Sebastian Vettel,21,36,,,,,,1,
2019,16,Russian Grand Prix,Ferrari,Sebastian Vettel,Charles Leclerc,32,234,,,,,,0,
2019,16,Russian Grand Prix,Haas F1 Team,Kevin Magnussen,Romain Grosjean,26,96,,,,,,0,
2019,16,Russian Grand Prix,Haas F1 Team,Romain Grosjean,Kevin Magnussen,33,158,,,,,,1,
2019,16,Russian Grand Prix,McLaren,Carlos Sainz,Lando Norris,25,96,6,8,8.0,4.0,1,1,1
2019,16,Russian Grand Prix,McLaren,Lando Norris,Carlos Sainz,19,15,8,6,4.0,8.0,0,0,0
2019,16,Russian Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,34,244,1,2,26.0,18.0,1,1,1
2019,16,Russian Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,30,133,2,1,18.0,26.0,0,0,1
2019,16,Russian Grand Prix,Racing Point,Lance Stroll,Sergio Pérez,20,56,11,7,0.0,6.0,0,0,0
2019,16,Russian Grand Prix,Racing Point,Sergio Pérez,Lance Stroll,29,170,7,11,6.0,0.0,1,1,1
2019,16,Russian Grand Prix,Red Bull,Alexander Albon,Max Verstappen,23,15,5,4,10.0,12.0,0,0,1
2019,16,Russian Grand Prix,Red Bull,Max Verstappen,Alexander Albon,21,96,4,5,12.0,10.0,1,1,1
2019,16,Russian Grand Prix,Renault,Daniel Ricciardo,Nico Hülkenberg,30,165,,,,,,0,
2019,16,Russian Grand Prix,Renault,Nico Hülkenberg,Daniel Ricciardo,32,171,,,,,,1,
2019,16,Russian Grand Prix,Toro Rosso,Daniil Kvyat,Pierre Gasly,25,87,12,14,0.0,0.0,1,0,1
2019,16,Russian Grand Prix,Toro Rosso,Pierre Gasly,Daniil Kvyat,23,41,14,12,0.0,0.0,0,1,0
2019,16,Russian Grand Prix,Williams,George Russell,Robert Kubica,21,15,,,,,,1,
2019,16,Russian Grand Prix,Williams,Robert Kubica,George Russell,34,91,,,,,,0,
2019,17,Japanese Grand Prix,Alfa Romeo,Antonio Giovinazzi,Kimi Räikkönen,25,18,14,12,0.0,0.0,0,1,0
2019,17,Japanese Grand Prix,Alfa Romeo,Kimi Räikkönen,Antonio Giovinazzi,39,309,12,14,0.0,0.0,1,0,1
2019,17,Japanese Grand Prix,Ferrari,Charles Leclerc,Sebastian Vettel,21,37,6,2,8.0,18.0,0,0,0
2019,17,Japanese Grand Prix,Ferrari,Sebastian Vettel,Charles Leclerc,32,235,2,6,18.0,8.0,1,1,1
2019,17,Japanese Grand Prix,Haas F1 Team,Kevin Magnussen,Romain Grosjean,27,97,15,13,0.0,0.0,0,,0
2019,17,Japanese Grand Prix,Haas F1 Team,Romain Grosjean,Kevin Magnussen,33,159,13,15,0.0,0.0,1,,1
2019,17,Japanese Grand Prix,McLaren,Carlos Sainz,Lando Norris,25,97,5,11,10.0,0.0,1,1,1
2019,17,Japanese Grand Prix,McLaren,Lando Norris,Carlos Sainz,19,16,11,5,0.0,10.0,0,0,0
2019,17,Japanese Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,34,245,3,1,16.0,25.0,0,0,0
2019,17,Japanese Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,30,134,1,3,25.0,16.0,1,1,1
2019,17,Japanese Grand Prix,Racing Point,Lance Stroll,Sergio Pérez,20,57,9,8,2.0,4.0,0,1,1
2019,17,Japanese Grand Prix,Racing Point,Sergio Pérez,Lance Stroll,29,171,8,9,4.0,2.0,1,0,1
2019,17,Japanese Grand Prix,Red Bull,Alexander Albon,Max Verstappen,23,16,,,,,,0,
2019,17,Japanese Grand Prix,Red Bull,Max Verstappen,Alexander Albon,22,97,,,,,,1,
2019,17,Japanese Grand Prix,Renault,Daniel Ricciardo,Nico Hülkenberg,30,166,,,,,,0,
2019,17,Japanese Grand Prix,Renault,Nico Hülkenberg,Daniel Ricciardo,32,172,,,,,,1,
2019,17,Japanese Grand Prix,Toro Rosso,Daniil Kvyat,Pierre Gasly,25,88,10,7,1.0,6.0,0,0,0
2019,17,Japanese Grand Prix,Toro Rosso,Pierre Gasly,Daniil Kvyat,23,42,7,10,6.0,1.0,1,1,1
2019,17,Japanese Grand Prix,Williams,George Russell,Robert Kubica,21,16,16,17,0.0,0.0,1,,1
2019,17,Japanese Grand Prix,Williams,Robert Kubica,George Russell,34,92,17,16,0.0,0.0,0,,1
2019,18,Mexican Grand Prix,Alfa Romeo,Antonio Giovinazzi,Kimi Räikkönen,25,19,,,,,,0,
2019,18,Mexican Grand Prix,Alfa Romeo,Kimi Räikkönen,Antonio Giovinazzi,40,310,,,,,,1,
2019,18,Mexican Grand Prix,Ferrari,Charles Leclerc,Sebastian Vettel,22,38,4,2,13.0,18.0,0,1,0
2019,18,Mexican Grand Prix,Ferrari,Sebastian Vettel,Charles Leclerc,32,236,2,4,18.0,13.0,1,0,1
2019,18,Mexican Grand Prix,Haas F1 Team,Kevin Magnussen,Romain Grosjean,27,98,15,17,0.0,0.0,1,1,1
2019,18,Mexican Grand Prix,Haas F1 Team,Romain Grosjean,Kevin Magnussen,33,160,17,15,0.0,0.0,0,0,0
2019,18,Mexican Grand Prix,McLaren,Carlos Sainz,Lando Norris,25,98,,,,,,1,
2019,18,Mexican Grand Prix,McLaren,Lando Norris,Carlos Sainz,19,17,,,,,,0,
2019,18,Mexican Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,34,246,1,3,25.0,15.0,1,1,1
2019,18,Mexican Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,30,135,3,1,15.0,25.0,0,0,0
2019,18,Mexican Grand Prix,Racing Point,Lance Stroll,Sergio Pérez,20,58,12,7,0.0,6.0,0,0,0
2019,18,Mexican Grand Prix,Racing Point,Sergio Pérez,Lance Stroll,29,172,7,12,6.0,0.0,1,1,1
2019,18,Mexican Grand Prix,Red Bull,Alexander Albon,Max Verstappen,23,17,5,6,10.0,8.0,1,0,1
2019,18,Mexican Grand Prix,Red Bull,Max Verstappen,Alexander Albon,22,98,6,5,8.0,10.0,0,1,1
2019,18,Mexican Grand Prix,Renault,Daniel Ricciardo,Nico Hülkenberg,30,167,8,10,4.0,1.0,1,0,1
2019,18,Mexican Grand Prix,Renault,Nico Hülkenberg,Daniel Ricciardo,32,173,10,8,1.0,4.0,0,1,0
2019,18,Mexican Grand Prix,Toro Rosso,Daniil Kvyat,Pierre Gasly,25,89,11,9,0.0,2.0,0,1,0
2019,18,Mexican Grand Prix,Toro Rosso,Pierre Gasly,Daniil Kvyat,23,43,9,11,2.0,0.0,1,0,1
2019,18,Mexican Grand Prix,Williams,George Russell,Robert Kubica,21,17,16,18,0.0,0.0,1,1,1
2019,18,Mexican Grand Prix,Williams,Robert Kubica,George Russell,34,93,18,16,0.0,0.0,0,0,0
2019,19,United States Grand Prix,Alfa Romeo,Antonio Giovinazzi,Kimi Räikkönen,25,20,14,11,0.0,0.0,0,1,0
2019,19,United States Grand Prix,Alfa Romeo,Kimi Räikkönen,Antonio Giovinazzi,40,311,11,14,0.0,0.0,1,0,1
2019,19,United States Grand Prix,Ferrari,Charles Leclerc,Sebastian Vettel,22,39,,,,,,0,
2019,19,United States Grand Prix,Ferrari,Sebastian Vettel,Charles Leclerc,32,237,,,,,,1,
2019,19,United States Grand Prix,Haas F1 Team,Kevin Magnussen,Romain Grosjean,27,99,,,,,,1,
2019,19,United States Grand Prix,Haas F1 Team,Romain Grosjean,Kevin Magnussen,33,161,,,,,,0,
2019,19,United States Grand Prix,McLaren,Carlos Sainz,Lando Norris,25,99,8,7,4.0,6.0,0,1,1
2019,19,United States Grand Prix,McLaren,Lando Norris,Carlos Sainz,19,17,7,8,6.0,4.0,1,0,1
2019,19,United States Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,34,247,2,1,18.0,25.0,0,0,1
2019,19,United States Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,30,136,1,2,25.0,18.0,1,1,1
2019,19,United States Grand Prix,Racing Point,Lance Stroll,Sergio Pérez,21,59,13,10,0.0,1.0,0,1,0
2019,19,United States Grand Prix,Racing Point,Sergio Pérez,Lance Stroll,29,173,10,13,1.0,0.0,1,0,1
2019,19,United States Grand Prix,Red Bull,Alexander Albon,Max Verstappen,23,18,5,3,10.0,15.0,0,0,0
2019,19,United States Grand Prix,Red Bull,Max Verstappen,Alexander Albon,22,99,3,5,15.0,10.0,1,1,1
2019,19,United States Grand Prix,Renault,Daniel Ricciardo,Nico Hülkenberg,30,168,6,9,8.0,2.0,1,1,1
2019,19,United States Grand Prix,Renault,Nico Hülkenberg,Daniel Ricciardo,32,174,9,6,2.0,8.0,0,0,0
2019,19,United States Grand Prix,Toro Rosso,Daniil Kvyat,Pierre Gasly,25,90,,,,,,0,
2019,19,United States Grand Prix,Toro Rosso,Pierre Gasly,Daniil Kvyat,23,44,,,,,,1,
2019,19,United States Grand Prix,Williams,George Russell,Robert Kubica,21,18,,,,,,1,
2019,19,United States Grand Prix,Williams,Robert Kubica,George Russell,34,94,,,,,,0,
2019,20,Brazilian Grand Prix,Alfa Romeo,Antonio Giovinazzi,Kimi Räikkönen,25,21,5,4,10.0,12.0,0,0,1
2019,20,Brazilian Grand Prix,Alfa Romeo,Kimi Räikkönen,Antonio Giovinazzi,40,312,4,5,12.0,10.0,1,1,1
2019,20,Brazilian Grand Prix,Ferrari,Charles Leclerc,Sebastian Vettel,22,40,,,,,,0,
2019,20,Brazilian Grand Prix,Ferrari,Sebastian Vettel,Charles Leclerc,32,238,,,,,,1,
2019,20,Brazilian Grand Prix,Haas F1 Team,Kevin Magnussen,Romain Grosjean,27,100,11,13,0.0,0.0,1,0,1
2019,20,Brazilian Grand Prix,Haas F1 Team,Romain Grosjean,Kevin Magnussen,33,162,13,11,0.0,0.0,0,1,0
2019,20,Brazilian Grand Prix,McLaren,Carlos Sainz,Lando Norris,25,100,3,8,15.0,4.0,1,,1
2019,20,Brazilian Grand Prix,McLaren,Lando Norris,Carlos Sainz,20,18,8,3,4.0,15.0,0,,0
2019,20,Brazilian Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,34,248,,,,,,1,
2019,20,Brazilian Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,30,137,,,,,,0,
2019,20,Brazilian Grand Prix,Racing Point,Lance Stroll,Sergio Pérez,21,60,,,,,,0,
2019,20,Brazilian Grand Prix,Racing Point,Sergio Pérez,Lance Stroll,29,174,,,,,,1,
2019,20,Brazilian Grand Prix,Red Bull,Alexander Albon,Max Verstappen,23,19,14,1,0.0,25.0,0,0,0
2019,20,Brazilian Grand Prix,Red Bull,Max Verstappen,Alexander Albon,22,100,1,14,25.0,0.0,1,1,1
2019,20,Brazilian Grand Prix,Renault,Daniel Ricciardo,Nico Hülkenberg,30,169,6,15,8.0,0.0,1,1,1
2019,20,Brazilian Grand Prix,Renault,Nico Hülkenberg,Daniel Ricciardo,32,175,15,6,0.0,8.0,0,0,0
2019,20,Brazilian Grand Prix,Toro Rosso,Daniil Kvyat,Pierre Gasly,25,91,10,2,1.0,18.0,0,0,0
2019,20,Brazilian Grand Prix,Toro Rosso,Pierre Gasly,Daniil Kvyat,23,45,2,10,18.0,1.0,1,1,1
2019,20,Brazilian Grand Prix,Williams,George Russell,Robert Kubica,21,19,12,16,0.0,0.0,1,1,1
2019,20,Brazilian Grand Prix,Williams,Robert Kubica,George Russell,34,95,16,12,0.0,0.0,0,0,0
2019,21,Abu Dhabi Grand Prix,Alfa Romeo,Antonio Giovinazzi,Kimi Räikkönen,25,22,16,13,0.0,0.0,0,1,0
2019,21,Abu Dhabi Grand Prix,Alfa Romeo,Kimi Räikkönen,Antonio Giovinazzi,40,313,13,16,0.0,0.0,1,0,1
2019,21,Abu Dhabi Grand Prix,Ferrari,Charles Leclerc,Sebastian Vettel,22,41,3,5,15.0,10.0,1,1,1
2019,21,Abu Dhabi Grand Prix,Ferrari,Sebastian Vettel,Charles Leclerc,32,239,5,3,10.0,15.0,0,0,0
2019,21,Abu Dhabi Grand Prix,Haas F1 Team,Kevin Magnussen,Romain Grosjean,27,101,14,15,0.0,0.0,1,1,1
2019,21,Abu Dhabi Grand Prix,Haas F1 Team,Romain Grosjean,Kevin Magnussen,33,163,15,14,0.0,0.0,0,0,1
2019,21,Abu Dhabi Grand Prix,McLaren,Carlos Sainz,Lando Norris,25,101,10,8,1.0,4.0,0,0,0
2019,21,Abu Dhabi Grand Prix,McLaren,Lando Norris,Carlos Sainz,20,19,8,10,4.0,1.0,1,1,1
2019,21,Abu Dhabi Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,34,249,1,4,26.0,12.0,1,1,1
2019,21,Abu Dhabi Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,30,138,4,1,12.0,26.0,0,0,0
2019,21,Abu Dhabi Grand Prix,Racing Point,Lance Stroll,Sergio Pérez,21,61,,,,,,0,
2019,21,Abu Dhabi Grand Prix,Racing Point,Sergio Pérez,Lance Stroll,29,175,,,,,,1,
2019,21,Abu Dhabi Grand Prix,Red Bull,Alexander Albon,Max Verstappen,23,20,6,2,8.0,18.0,0,0,0
2019,21,Abu Dhabi Grand Prix,Red Bull,Max Verstappen,Alexander Albon,22,101,2,6,18.0,8.0,1,1,1
2019,21,Abu Dhabi Grand Prix,Renault,Daniel Ricciardo,Nico Hülkenberg,30,170,11,12,0.0,0.0,1,1,1
2019,21,Abu Dhabi Grand Prix,Renault,Nico Hülkenberg,Daniel Ricciardo,32,176,12,11,0.0,0.0,0,0,1
2019,21,Abu Dhabi Grand Prix,Toro Rosso,Daniil Kvyat,Pierre Gasly,25,92,9,18,2.0,0.0,1,0,1
2019,21,Abu Dhabi Grand Prix,Toro Rosso,Pierre Gasly,Daniil Kvyat,23,46,18,9,0.0,2.0,0,1,0
2019,21,Abu Dhabi Grand Prix,Williams,George Russell,Robert Kubica,21,20,17,19,0.0,0.0,1,1,1
2019,21,Abu Dhabi Grand Prix,Williams,Robert Kubica,George Russell,34,96,19,17,0.0,0.0,0,0,0
2020,1,Austrian Grand Prix,Alfa Romeo,Antonio Giovinazzi,Kimi Räikkönen,26,23,,,,,,1,
2020,1,Austrian Grand Prix,Alfa Romeo,Kimi Räikkönen,Antonio Giovinazzi,40,314,,,,,,0,
2020,1,Austrian Grand Prix,AlphaTauri,Daniil Kvyat,Pierre Gasly,26,93,,,,,,0,
2020,1,Austrian Grand Prix,AlphaTauri,Pierre Gasly,Daniil Kvyat,24,47,,,,,,1,
2020,1,Austrian Grand Prix,Ferrari,Charles Leclerc,Sebastian Vettel,22,42,2,10,18.0,1.0,1,1,1
2020,1,Austrian Grand Prix,Ferrari,Sebastian Vettel,Charles Leclerc,33,240,10,2,1.0,18.0,0,0,0
2020,1,Austrian Grand Prix,Haas F1 Team,Kevin Magnussen,Romain Grosjean,27,102,,,,,,0,
2020,1,Austrian Grand Prix,Haas F1 Team,Romain Grosjean,Kevin Magnussen,34,164,,,,,,1,
2020,1,Austrian Grand Prix,McLaren,Carlos Sainz,Lando Norris,25,102,5,3,10.0,16.0,0,0,0
2020,1,Austrian Grand Prix,McLaren,Lando Norris,Carlos Sainz,20,20,3,5,16.0,10.0,1,1,1
2020,1,Austrian Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,35,250,4,1,12.0,25.0,0,0,0
2020,1,Austrian Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,30,139,1,4,25.0,12.0,1,1,1
2020,1,Austrian Grand Prix,Racing Point,Lance Stroll,Sergio Pérez,21,62,,,,,,0,
2020,1,Austrian Grand Prix,Racing Point,Sergio Pérez,Lance Stroll,30,176,,,,,,1,
2020,1,Austrian Grand Prix,Red Bull,Alexander Albon,Max Verstappen,24,21,,,,,,0,
2020,1,Austrian Grand Prix,Red Bull,Max Verstappen,Alexander Albon,22,102,,,,,,1,
2020,1,Austrian Grand Prix,Renault,Daniel Ricciardo,Esteban Ocon,31,171,,,,,,1,
2020,1,Austrian Grand Prix,Renault,Esteban Ocon,Daniel Ricciardo,23,50,,,,,,0,
2020,1,Austrian Grand Prix,Williams,George Russell,Nicholas Latifi,22,21,,,,,,1,
2020,1,Austrian Grand Prix,Williams,Nicholas Latifi,George Russell,25,0,,,,,,0,
2020,2,Styrian Grand Prix,Alfa Romeo,Antonio Giovinazzi,Kimi Räikkönen,26,24,14,11,0.0,0.0,0,0,0
2020,2,Styrian Grand Prix,Alfa Romeo,Kimi Räikkönen,Antonio Giovinazzi,40,315,11,14,0.0,0.0,1,1,1
2020,2,Styrian Grand Prix,AlphaTauri,Daniil Kvyat,Pierre Gasly,26,94,10,15,1.0,0.0,1,0,1
2020,2,Styrian Grand Prix,AlphaTauri,Pierre Gasly,Daniil Kvyat,24,48,15,10,0.0,1.0,0,1,0
2020,2,Styrian Grand Prix,Ferrari,Charles Leclerc,Sebastian Vettel,22,43,,,,,,0,
2020,2,Styrian Grand Prix,Ferrari,Sebastian Vettel,Charles Leclerc,33,241,,,,,,1,
2020,2,Styrian Grand Prix,Haas F1 Team,Kevin Magnussen,Romain Grosjean,27,103,12,13,0.0,0.0,1,,1
2020,2,Styrian Grand Prix,Haas F1 Team,Romain Grosjean,Kevin Magnussen,34,165,13,12,0.0,0.0,0,,1
2020,2,Styrian Grand Prix,McLaren,Carlos Sainz,Lando Norris,25,103,9,5,3.0,10.0,0,1,0
2020,2,Styrian Grand Prix,McLaren,Lando Norris,Carlos Sainz,20,21,5,9,10.0,3.0,1,0,1
2020,2,Styrian Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,35,251,1,2,25.0,18.0,1,1,1
2020,2,Styrian Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,30,140,2,1,18.0,25.0,0,0,1
2020,2,Styrian Grand Prix,Racing Point,Lance Stroll,Sergio Pérez,21,63,7,6,6.0,8.0,0,1,1
2020,2,Styrian Grand Prix,Racing Point,Sergio Pérez,Lance Stroll,30,177,6,7,8.0,6.0,1,0,1
2020,2,Styrian Grand Prix,Red Bull,Alexander Albon,Max Verstappen,24,22,4,3,12.0,15.0,0,0,1
2020,2,Styrian Grand Prix,Red Bull,Max Verstappen,Alexander Albon,22,103,3,4,15.0,12.0,1,1,1
2020,2,Styrian Grand Prix,Renault,Daniel Ricciardo,Esteban Ocon,31,172,,,,,,0,
2020,2,Styrian Grand Prix,Renault,Esteban Ocon,Daniel Ricciardo,23,51,,,,,,1,
2020,2,Styrian Grand Prix,Williams,George Russell,Nicholas Latifi,22,22,16,17,0.0,0.0,1,1,1
2020,2,Styrian Grand Prix,Williams,Nicholas Latifi,George Russell,25,1,17,16,0.0,0.0,0,0,1
2020,3,Hungarian Grand Prix,Alfa Romeo,Antonio Giovinazzi,Kimi Räikkönen,26,25,17,15,0.0,0.0,0,1,0
2020,3,Hungarian Grand Prix,Alfa Romeo,Kimi Räikkönen,Antonio Giovinazzi,40,316,15,17,0.0,0.0,1,0,1
2020,3,Hungarian Grand Prix,AlphaTauri,Daniil Kvyat,Pierre Gasly,26,95,,,,,,0,
2020,3,Hungarian Grand Prix,AlphaTauri,Pierre Gasly,Daniil Kvyat,24,49,,,,,,1,
2020,3,Hungarian Grand Prix,Ferrari,Charles Leclerc,Sebastian Vettel,22,44,11,6,0.0,8.0,0,0,0
2020,3,Hungarian Grand Prix,Ferrari,Sebastian Vettel,Charles Leclerc,33,242,6,11,8.0,0.0,1,1,1
2020,3,Hungarian Grand Prix,Haas F1 Team,Kevin Magnussen,Romain Grosjean,27,104,10,16,1.0,0.0,1,1,1
2020,3,Hungarian Grand Prix,Haas F1 Team,Romain Grosjean,Kevin Magnussen,34,166,16,10,0.0,1.0,0,0,0
2020,3,Hungarian Grand Prix,McLaren,Carlos Sainz,Lando Norris,25,104,9,13,2.0,0.0,1,0,1
2020,3,Hungarian Grand Prix,McLaren,Lando Norris,Carlos Sainz,20,22,13,9,0.0,2.0,0,1,0
2020,3,Hungarian Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,35,252,1,3,26.0,15.0,1,1,1
2020,3,Hungarian Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,30,141,3,1,15.0,26.0,0,0,0
2020,3,Hungarian Grand Prix,Racing Point,Lance Stroll,Sergio Pérez,21,64,4,7,12.0,6.0,1,1,1
2020,3,Hungarian Grand Prix,Racing Point,Sergio Pérez,Lance Stroll,30,178,7,4,6.0,12.0,0,0,0
2020,3,Hungarian Grand Prix,Red Bull,Alexander Albon,Max Verstappen,24,23,5,2,10.0,18.0,0,0,0
2020,3,Hungarian Grand Prix,Red Bull,Max Verstappen,Alexander Albon,22,104,2,5,18.0,10.0,1,1,1
2020,3,Hungarian Grand Prix,Renault,Daniel Ricciardo,Esteban Ocon,31,173,8,14,4.0,0.0,1,1,1
2020,3,Hungarian Grand Prix,Renault,Esteban Ocon,Daniel Ricciardo,23,52,14,8,0.0,4.0,0,0,0
2020,3,Hungarian Grand Prix,Williams,George Russell,Nicholas Latifi,22,23,18,19,0.0,0.0,1,1,1
2020,3,Hungarian Grand Prix,Williams,Nicholas Latifi,George Russell,25,2,19,18,0.0,0.0,0,0,1
2020,4,British Grand Prix,Alfa Romeo,Antonio Giovinazzi,Kimi Räikkönen,26,26,14,17,0.0,0.0,1,1,1
2020,4,British Grand Prix,Alfa Romeo,Kimi Räikkönen,Antonio Giovinazzi,40,317,17,14,0.0,0.0,0,0,0
2020,4,British Grand Prix,AlphaTauri,Daniil Kvyat,Pierre Gasly,26,96,,,,,,0,
2020,4,British Grand Prix,AlphaTauri,Pierre Gasly,Daniil Kvyat,24,50,,,,,,1,
2020,4,British Grand Prix,Ferrari,Charles Leclerc,Sebastian Vettel,22,45,3,10,15.0,1.0,1,1,1
2020,4,British Grand Prix,Ferrari,Sebastian Vettel,Charles Leclerc,33,243,10,3,1.0,15.0,0,0,0
2020,4,British Grand Prix,Haas F1 Team,Kevin Magnussen,Romain Grosjean,27,105,,,,,,1,
2020,4,British Grand Prix,Haas F1 Team,Romain Grosjean,Kevin Magnussen,34,167,,,,,,0,
2020,4,British Grand Prix,McLaren,Carlos Sainz,Lando Norris,25,105,13,5,0.0,10.0,0,0,0
2020,4,British Grand Prix,McLaren,Lando Norris,Carlos Sainz,20,23,5,13,10.0,0.0,1,1,1
2020,4,British Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,35,253,1,11,25.0,0.0,1,1,1
2020,4,British Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,30,142,11,1,0.0,25.0,0,0,0
2020,4,British Grand Prix,Racing Point,Lance Stroll,Nico Hülkenberg,21,65,,,,,,1,
2020,4,British Grand Prix,Racing Point,Nico Hülkenberg,Lance Stroll,32,177,,,,,,0,
2020,4,British Grand Prix,Red Bull,Alexander Albon,Max Verstappen,24,24,8,2,4.0,19.0,0,0,0
2020,4,British Grand Prix,Red Bull,Max Verstappen,Alexander Albon,22,105,2,8,19.0,4.0,1,1,1
2020,4,British Grand Prix,Renault,Daniel Ricciardo,Esteban Ocon,31,174,4,6,12.0,8.0,1,1,1
2020,4,British Grand Prix,Renault,Esteban Ocon,Daniel Ricciardo,23,53,6,4,8.0,12.0,0,0,0
2020,4,British Grand Prix,Williams,George Russell,Nicholas Latifi,22,24,12,15,0.0,0.0,1,1,1
2020,4,British Grand Prix,Williams,Nicholas Latifi,George Russell,25,3,15,12,0.0,0.0,0,0,0
2020,5,70th Anniversary Grand Prix,Alfa Romeo,Antonio Giovinazzi,Kimi Räikkönen,26,27,17,15,0.0,0.0,0,1,0
2020,5,70th Anniversary Grand Prix,Alfa Romeo,Kimi Räikkönen,Antonio Giovinazzi,40,318,15,17,0.0,0.0,1,0,1
2020,5,70th Anniversary Grand Prix,AlphaTauri,Daniil Kvyat,Pierre Gasly,26,97,10,11,1.0,0.0,1,0,1
2020,5,70th Anniversary Grand Prix,AlphaTauri,Pierre Gasly,Daniil Kvyat,24,51,11,10,0.0,1.0,0,1,1
2020,5,70th Anniversary Grand Prix,Ferrari,Charles Leclerc,Sebastian Vettel,22,46,4,12,12.0,0.0,1,1,1
2020,5,70th Anniversary Grand Prix,Ferrari,Sebastian Vettel,Charles Leclerc,33,244,12,4,0.0,12.0,0,0,0
2020,5,70th Anniversary Grand Prix,Haas F1 Team,Kevin Magnussen,Romain Grosjean,27,106,,,,,,0,
2020,5,70th Anniversary Grand Prix,Haas F1 Team,Romain Grosjean,Kevin Magnussen,34,168,,,,,,1,
2020,5,70th Anniversary Grand Prix,McLaren,Carlos Sainz,Lando Norris,25,106,13,9,0.0,2.0,0,0,0
2020,5,70th Anniversary Grand Prix,McLaren,Lando Norris,Carlos Sainz,20,24,9,13,2.0,0.0,1,1,1
2020,5,70th Anniversary Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,35,254,2,3,19.0,15.0,1,0,1
2020,5,70th Anniversary Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,30,143,3,2,15.0,19.0,0,1,1
2020,5,70th Anniversary Grand Prix,Racing Point,Lance Stroll,Nico Hülkenberg,21,66,6,7,8.0,6.0,1,0,1
2020,5,70th Anniversary Grand Prix,Racing Point,Nico Hülkenberg,Lance Stroll,32,177,7,6,6.0,8.0,0,1,1
2020,5,70th Anniversary Grand Prix,Red Bull,Alexander Albon,Max Verstappen,24,25,5,1,10.0,25.0,0,0,0
2020,5,70th Anniversary Grand Prix,Red Bull,Max Verstappen,Alexander Albon,22,106,1,5,25.0,10.0,1,1,1
2020,5,70th Anniversary Grand Prix,Renault,Daniel Ricciardo,Esteban Ocon,31,175,14,8,0.0,4.0,0,1,0
2020,5,70th Anniversary Grand Prix,Renault,Esteban Ocon,Daniel Ricciardo,23,54,8,14,4.0,0.0,1,0,1
2020,5,70th Anniversary Grand Prix,Williams,George Russell,Nicholas Latifi,22,25,18,19,0.0,0.0,1,1,1
2020,5,70th Anniversary Grand Prix,Williams,Nicholas Latifi,George Russell,25,4,19,18,0.0,0.0,0,0,1
2020,6,Spanish Grand Prix,Alfa Romeo,Antonio Giovinazzi,Kimi Räikkönen,26,28,16,14,0.0,0.0,0,0,0
2020,6,Spanish Grand Prix,Alfa Romeo,Kimi Räikkönen,Antonio Giovinazzi,40,319,14,16,0.0,0.0,1,1,1
2020,6,Spanish Grand Prix,AlphaTauri,Daniil Kvyat,Pierre Gasly,26,98,12,9,0.0,2.0,0,0,0
2020,6,Spanish Grand Prix,AlphaTauri,Pierre Gasly,Daniil Kvyat,24,52,9,12,2.0,0.0,1,1,1
2020,6,Spanish Grand Prix,Ferrari,Charles Leclerc,Sebastian Vettel,22,47,,,,,,1,
2020,6,Spanish Grand Prix,Ferrari,Sebastian Vettel,Charles Leclerc,33,245,,,,,,0,
2020,6,Spanish Grand Prix,Haas F1 Team,Kevin Magnussen,Romain Grosjean,27,107,15,19,0.0,0.0,1,1,1
2020,6,Spanish Grand Prix,Haas F1 Team,Romain Grosjean,Kevin Magnussen,34,169,19,15,0.0,0.0,0,0,0
2020,6,Spanish Grand Prix,McLaren,Carlos Sainz,Lando Norris,25,107,6,10,8.0,1.0,1,1,1
2020,6,Spanish Grand Prix,McLaren,Lando Norris,Carlos Sainz,20,25,10,6,1.0,8.0,0,0,0
2020,6,Spanish Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,35,255,1,3,25.0,16.0,1,1,1
2020,6,Spanish Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,30,144,3,1,16.0,25.0,0,0,0
2020,6,Spanish Grand Prix,Racing Point,Lance Stroll,Sergio Pérez,21,67,4,5,12.0,10.0,1,0,1
2020,6,Spanish Grand Prix,Racing Point,Sergio Pérez,Lance Stroll,30,179,5,4,10.0,12.0,0,1,1
2020,6,Spanish Grand Prix,Red Bull,Alexander Albon,Max Verstappen,24,26,8,2,4.0,18.0,0,0,0
2020,6,Spanish Grand Prix,Red Bull,Max Verstappen,Alexander Albon,22,107,2,8,18.0,4.0,1,1,1
2020,6,Spanish Grand Prix,Renault,Daniel Ricciardo,Esteban Ocon,31,176,11,13,0.0,0.0,1,1,1
2020,6,Spanish Grand Prix,Renault,Esteban Ocon,Daniel Ricciardo,23,55,13,11,0.0,0.0,0,0,0
2020,6,Spanish Grand Prix,Williams,George Russell,Nicholas Latifi,22,26,17,18,0.0,0.0,1,1,1
2020,6,Spanish Grand Prix,Williams,Nicholas Latifi,George Russell,25,5,18,17,0.0,0.0,0,0,1
2020,7,Belgian Grand Prix,Alfa Romeo,Antonio Giovinazzi,Kimi Räikkönen,26,29,,,,,,0,
2020,7,Belgian Grand Prix,Alfa Romeo,Kimi Räikkönen,Antonio Giovinazzi,40,320,,,,,,1,
2020,7,Belgian Grand Prix,AlphaTauri,Daniil Kvyat,Pierre Gasly,26,99,11,8,0.0,4.0,0,1,0
2020,7,Belgian Grand Prix,AlphaTauri,Pierre Gasly,Daniil Kvyat,24,53,8,11,4.0,0.0,1,0,1
2020,7,Belgian Grand Prix,Ferrari,Charles Leclerc,Sebastian Vettel,22,48,14,13,0.0,0.0,0,1,1
2020,7,Belgian Grand Prix,Ferrari,Sebastian Vettel,Charles Leclerc,33,246,13,14,0.0,0.0,1,0,1
2020,7,Belgian Grand Prix,Haas F1 Team,Kevin Magnussen,Romain Grosjean,27,108,17,15,0.0,0.0,0,0,0
2020,7,Belgian Grand Prix,Haas F1 Team,Romain Grosjean,Kevin Magnussen,34,170,15,17,0.0,0.0,1,1,1
2020,7,Belgian Grand Prix,McLaren,Carlos Sainz,Lando Norris,25,108,,,,,,1,
2020,7,Belgian Grand Prix,McLaren,Lando Norris,Carlos Sainz,20,26,,,,,,0,
2020,7,Belgian Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,35,256,1,2,25.0,18.0,1,1,1
2020,7,Belgian Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,31,145,2,1,18.0,25.0,0,0,1
2020,7,Belgian Grand Prix,Racing Point,Lance Stroll,Sergio Pérez,21,68,9,10,2.0,1.0,1,0,1
2020,7,Belgian Grand Prix,Racing Point,Sergio Pérez,Lance Stroll,30,180,10,9,1.0,2.0,0,1,1
2020,7,Belgian Grand Prix,Red Bull,Alexander Albon,Max Verstappen,24,27,6,3,8.0,15.0,0,0,0
2020,7,Belgian Grand Prix,Red Bull,Max Verstappen,Alexander Albon,22,108,3,6,15.0,8.0,1,1,1
2020,7,Belgian Grand Prix,Renault,Daniel Ricciardo,Esteban Ocon,31,177,4,5,13.0,10.0,1,1,1
2020,7,Belgian Grand Prix,Renault,Esteban Ocon,Daniel Ricciardo,23,56,5,4,10.0,13.0,0,0,1
2020,7,Belgian Grand Prix,Williams,George Russell,Nicholas Latifi,22,27,,,,,,1,
2020,7,Belgian Grand Prix,Williams,Nicholas Latifi,George Russell,25,6,,,,,,0,
2020,8,Italian Grand Prix,Alfa Romeo,Antonio Giovinazzi,Kimi Räikkönen,26,30,16,13,0.0,0.0,0,0,0
2020,8,Italian Grand Prix,Alfa Romeo,Kimi Räikkönen,Antonio Giovinazzi,40,321,13,16,0.0,0.0,1,1,1
2020,8,Italian Grand Prix,AlphaTauri,Daniil Kvyat,Pierre Gasly,26,100,9,1,2.0,25.0,0,0,0
2020,8,Italian Grand Prix,AlphaTauri,Pierre Gasly,Daniil Kvyat,24,54,1,9,25.0,2.0,1,1,1
2020,8,Italian Grand Prix,Ferrari,Charles Leclerc,Sebastian Vettel,22,49,,,,,,1,
2020,8,Italian Grand Prix,Ferrari,Sebastian Vettel,Charles Leclerc,33,247,,,,,,0,
2020,8,Italian Grand Prix,Haas F1 Team,Kevin Magnussen,Romain Grosjean,27,109,,,,,,1,
2020,8,Italian Grand Prix,Haas F1 Team,Romain Grosjean,Kevin Magnussen,34,171,,,,,,0,
2020,8,Italian Grand Prix,McLaren,Carlos Sainz,Lando Norris,26,108,2,4,18.0,12.0,1,1,1
2020,8,Italian Grand Prix,McLaren,Lando Norris,Carlos Sainz,20,27,4,2,12.0,18.0,0,0,0
2020,8,Italian Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,35,257,7,5,7.0,10.0,0,1,0
2020,8,Italian Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,31,146,5,7,10.0,7.0,1,0,1
2020,8,Italian Grand Prix,Racing Point,Lance Stroll,Sergio Pérez,21,69,3,10,15.0,1.0,1,0,1
2020,8,Italian Grand Prix,Racing Point,Sergio Pérez,Lance Stroll,30,181,10,3,1.0,15.0,0,1,0
2020,8,Italian Grand Prix,Red Bull,Alexander Albon,Max Verstappen,24,28,,,,,,0,
2020,8,Italian Grand Prix,Red Bull,Max Verstappen,Alexander Albon,22,109,,,,,,1,
2020,8,Italian Grand Prix,Renault,Daniel Ricciardo,Esteban Ocon,31,178,6,8,8.0,4.0,1,1,1
2020,8,Italian Grand Prix,Renault,Esteban Ocon,Daniel Ricciardo,23,57,8,6,4.0,8.0,0,0,0
2020,8,Italian Grand Prix,Williams,George Russell,Nicholas Latifi,22,28,14,11,0.0,0.0,0,1,0
2020,8,Italian Grand Prix,Williams,Nicholas Latifi,George Russell,25,7,11,14,0.0,0.0,1,0,1
2020,9,Tuscan Grand Prix,Alfa Romeo,Antonio Giovinazzi,Kimi Räikkönen,26,31,,,,,,0,
2020,9,Tuscan Grand Prix,Alfa Romeo,Kimi Räikkönen,Antonio Giovinazzi,40,322,,,,,,1,
2020,9,Tuscan Grand Prix,AlphaTauri,Daniil Kvyat,Pierre Gasly,26,101,,,,,,1,
2020,9,Tuscan Grand Prix,AlphaTauri,Pierre Gasly,Daniil Kvyat,24,55,,,,,,0,
2020,9,Tuscan Grand Prix,Ferrari,Charles Leclerc,Sebastian Vettel,22,50,8,10,4.0,1.0,1,1,1
2020,9,Tuscan Grand Prix,Ferrari,Sebastian Vettel,Charles Leclerc,33,248,10,8,1.0,4.0,0,0,0
2020,9,Tuscan Grand Prix,Haas F1 Team,Kevin Magnussen,Romain Grosjean,27,110,,,,,,0,
2020,9,Tuscan Grand Prix,Haas F1 Team,Romain Grosjean,Kevin Magnussen,34,172,,,,,,1,
2020,9,Tuscan Grand Prix,McLaren,Carlos Sainz,Lando Norris,26,109,,,,,,1,
2020,9,Tuscan Grand Prix,McLaren,Lando Norris,Carlos Sainz,20,28,,,,,,0,
2020,9,Tuscan Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,35,258,1,2,26.0,18.0,1,1,1
2020,9,Tuscan Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,31,147,2,1,18.0,26.0,0,0,1
2020,9,Tuscan Grand Prix,Racing Point,Lance Stroll,Sergio Pérez,21,70,,,,,,0,
2020,9,Tuscan Grand Prix,Racing Point,Sergio Pérez,Lance Stroll,30,182,,,,,,1,
2020,9,Tuscan Grand Prix,Red Bull,Alexander Albon,Max Verstappen,24,29,,,,,,0,
2020,9,Tuscan Grand Prix,Red Bull,Max Verstappen,Alexander Albon,22,110,,,,,,1,
2020,9,Tuscan Grand Prix,Renault,Daniel Ricciardo,Esteban Ocon,31,179,,,,,,1,
2020,9,Tuscan Grand Prix,Renault,Esteban Ocon,Daniel Ricciardo,23,58,,,,,,0,
2020,9,Tuscan Grand Prix,Williams,George Russell,Nicholas Latifi,22,29,,,,,,1,
2020,9,Tuscan Grand Prix,Williams,Nicholas Latifi,George Russell,25,8,,,,,,0,
2020,10,Russian Grand Prix,Alfa Romeo,Antonio Giovinazzi,Kimi Räikkönen,26,32,11,14,0.0,0.0,1,1,1
2020,10,Russian Grand Prix,Alfa Romeo,Kimi Räikkönen,Antonio Giovinazzi,40,323,14,11,0.0,0.0,0,0,0
2020,10,Russian Grand Prix,AlphaTauri,Daniil Kvyat,Pierre Gasly,26,102,8,9,4.0,2.0,1,0,1
2020,10,Russian Grand Prix,AlphaTauri,Pierre Gasly,Daniil Kvyat,24,56,9,8,2.0,4.0,0,1,1
2020,10,Russian Grand Prix,Ferrari,Charles Leclerc,Sebastian Vettel,22,51,6,13,8.0,0.0,1,1,1
2020,10,Russian Grand Prix,Ferrari,Sebastian Vettel,Charles Leclerc,33,249,13,6,0.0,8.0,0,0,0
2020,10,Russian Grand Prix,Haas F1 Team,Kevin Magnussen,Romain Grosjean,27,111,12,17,0.0,0.0,1,0,1
2020,10,Russian Grand Prix,Haas F1 Team,Romain Grosjean,Kevin Magnussen,34,173,17,12,0.0,0.0,0,1,0
2020,10,Russian Grand Prix,McLaren,Carlos Sainz,Lando Norris,26,110,,,,,,1,
2020,10,Russian Grand Prix,McLaren,Lando Norris,Carlos Sainz,20,29,,,,,,0,
2020,10,Russian Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,35,259,3,1,15.0,26.0,0,1,0
2020,10,Russian Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,31,148,1,3,26.0,15.0,1,0,1
2020,10,Russian Grand Prix,Racing Point,Lance Stroll,Sergio Pérez,21,71,,,,,,0,
2020,10,Russian Grand Prix,Racing Point,Sergio Pérez,Lance Stroll,30,183,,,,,,1,
2020,10,Russian Grand Prix,Red Bull,Alexander Albon,Max Verstappen,24,30,10,2,1.0,18.0,0,0,0
2020,10,Russian Grand Prix,Red Bull,Max Verstappen,Alexander Albon,22,111,2,10,18.0,1.0,1,1,1
2020,10,Russian Grand Prix,Renault,Daniel Ricciardo,Esteban Ocon,31,180,5,7,10.0,6.0,1,1,1
2020,10,Russian Grand Prix,Renault,Esteban Ocon,Daniel Ricciardo,24,59,7,5,6.0,10.0,0,0,0
2020,10,Russian Grand Prix,Williams,George Russell,Nicholas Latifi,22,30,18,16,0.0,0.0,0,1,0
2020,10,Russian Grand Prix,Williams,Nicholas Latifi,George Russell,25,9,16,18,0.0,0.0,1,0,1
2020,11,Eifel Grand Prix,Alfa Romeo,Antonio Giovinazzi,Kimi Räikkönen,26,33,10,12,1.0,0.0,1,1,1
2020,11,Eifel Grand Prix,Alfa Romeo,Kimi Räikkönen,Antonio Giovinazzi,40,324,12,10,0.0,1.0,0,0,0
2020,11,Eifel Grand Prix,AlphaTauri,Daniil Kvyat,Pierre Gasly,26,103,15,6,0.0,8.0,0,0,0
2020,11,Eifel Grand Prix,AlphaTauri,Pierre Gasly,Daniil Kvyat,24,57,6,15,8.0,0.0,1,1,1
2020,11,Eifel Grand Prix,Ferrari,Charles Leclerc,Sebastian Vettel,22,52,7,11,6.0,0.0,1,1,1
2020,11,Eifel Grand Prix,Ferrari,Sebastian Vettel,Charles Leclerc,33,250,11,7,0.0,6.0,0,0,0
2020,11,Eifel Grand Prix,Haas F1 Team,Kevin Magnussen,Romain Grosjean,28,112,13,9,0.0,2.0,0,1,0
2020,11,Eifel Grand Prix,Haas F1 Team,Romain Grosjean,Kevin Magnussen,34,174,9,13,2.0,0.0,1,0,1
2020,11,Eifel Grand Prix,McLaren,Carlos Sainz,Lando Norris,26,111,,,,,,0,
2020,11,Eifel Grand Prix,McLaren,Lando Norris,Carlos Sainz,20,30,,,,,,1,
2020,11,Eifel Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,35,260,,,,,,0,
2020,11,Eifel Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,31,149,,,,,,1,
2020,11,Eifel Grand Prix,Racing Point,Nico Hülkenberg,Sergio Pérez,33,178,8,4,4.0,12.0,0,0,0
2020,11,Eifel Grand Prix,Racing Point,Sergio Pérez,Nico Hülkenberg,30,184,4,8,12.0,4.0,1,1,1
2020,11,Eifel Grand Prix,Red Bull,Alexander Albon,Max Verstappen,24,31,,,,,,0,
2020,11,Eifel Grand Prix,Red Bull,Max Verstappen,Alexander Albon,23,112,,,,,,1,
2020,11,Eifel Grand Prix,Renault,Daniel Ricciardo,Esteban Ocon,31,181,,,,,,1,
2020,11,Eifel Grand Prix,Renault,Esteban Ocon,Daniel Ricciardo,24,60,,,,,,0,
2020,11,Eifel Grand Prix,Williams,George Russell,Nicholas Latifi,22,31,,,,,,1,
2020,11,Eifel Grand Prix,Williams,Nicholas Latifi,George Russell,25,10,,,,,,0,
2020,12,Portuguese Grand Prix,Alfa Romeo,Antonio Giovinazzi,Kimi Räikkönen,26,34,15,11,0.0,0.0,0,0,0
2020,12,Portuguese Grand Prix,Alfa Romeo,Kimi Räikkönen,Antonio Giovinazzi,41,325,11,15,0.0,0.0,1,1,1
2020,12,Portuguese Grand Prix,AlphaTauri,Daniil Kvyat,Pierre Gasly,26,104,19,5,0.0,10.0,0,0,0
2020,12,Portuguese Grand Prix,AlphaTauri,Pierre Gasly,Daniil Kvyat,24,58,5,19,10.0,0.0,1,1,1
2020,12,Portuguese Grand Prix,Ferrari,Charles Leclerc,Sebastian Vettel,23,53,4,10,12.0,1.0,1,1,1
2020,12,Portuguese Grand Prix,Ferrari,Sebastian Vettel,Charles Leclerc,33,251,10,4,1.0,12.0,0,0,0
2020,12,Portuguese Grand Prix,Haas F1 Team,Kevin Magnussen,Romain Grosjean,28,113,16,17,0.0,0.0,1,0,1
2020,12,Portuguese Grand Prix,Haas F1 Team,Romain Grosjean,Kevin Magnussen,34,175,17,16,0.0,0.0,0,1,1
2020,12,Portuguese Grand Prix,McLaren,Carlos Sainz,Lando Norris,26,112,6,13,8.0,0.0,1,1,1
2020,12,Portuguese Grand Prix,McLaren,Lando Norris,Carlos Sainz,20,31,13,6,0.0,8.0,0,0,0
2020,12,Portuguese Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,35,261,1,2,26.0,18.0,1,1,1
2020,12,Portuguese Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,31,150,2,1,18.0,26.0,0,0,1
2020,12,Portuguese Grand Prix,Racing Point,Lance Stroll,Sergio Pérez,21,72,,,,,,0,
2020,12,Portuguese Grand Prix,Racing Point,Sergio Pérez,Lance Stroll,30,185,,,,,,1,
2020,12,Portuguese Grand Prix,Red Bull,Alexander Albon,Max Verstappen,24,32,12,3,0.0,15.0,0,0,0
2020,12,Portuguese Grand Prix,Red Bull,Max Verstappen,Alexander Albon,23,113,3,12,15.0,0.0,1,1,1
2020,12,Portuguese Grand Prix,Renault,Daniel Ricciardo,Esteban Ocon,31,182,9,8,2.0,4.0,0,1,1
2020,12,Portuguese Grand Prix,Renault,Esteban Ocon,Daniel Ricciardo,24,61,8,9,4.0,2.0,1,0,1
2020,12,Portuguese Grand Prix,Williams,George Russell,Nicholas Latifi,22,32,14,18,0.0,0.0,1,1,1
2020,12,Portuguese Grand Prix,Williams,Nicholas Latifi,George Russell,25,11,18,14,0.0,0.0,0,0,0
2020,13,Emilia Romagna Grand Prix,Alfa Romeo,Antonio Giovinazzi,Kimi Räikkönen,26,35,10,9,1.0,2.0,0,0,1
2020,13,Emilia Romagna Grand Prix,Alfa Romeo,Kimi Räikkönen,Antonio Giovinazzi,41,326,9,10,2.0,1.0,1,1,1
2020,13,Emilia Romagna Grand Prix,AlphaTauri,Daniil Kvyat,Pierre Gasly,26,105,,,,,,0,
2020,13,Emilia Romagna Grand Prix,AlphaTauri,Pierre Gasly,Daniil Kvyat,24,59,,,,,,1,
2020,13,Emilia Romagna Grand Prix,Ferrari,Charles Leclerc,Sebastian Vettel,23,54,5,12,10.0,0.0,1,1,1
2020,13,Emilia Romagna Grand Prix,Ferrari,Sebastian Vettel,Charles Leclerc,33,252,12,5,0.0,10.0,0,0,0
2020,13,Emilia Romagna Grand Prix,Haas F1 Team,Kevin Magnussen,Romain Grosjean,28,114,,,,,,0,
2020,13,Emilia Romagna Grand Prix,Haas F1 Team,Romain Grosjean,Kevin Magnussen,34,176,,,,,,1,
2020,13,Emilia Romagna Grand Prix,McLaren,Carlos Sainz,Lando Norris,26,113,7,8,6.0,4.0,1,0,1
2020,13,Emilia Romagna Grand Prix,McLaren,Lando Norris,Carlos Sainz,20,32,8,7,4.0,6.0,0,1,1
2020,13,Emilia Romagna Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,35,262,1,2,26.0,18.0,1,0,1
2020,13,Emilia Romagna Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,31,151,2,1,18.0,26.0,0,1,1
2020,13,Emilia Romagna Grand Prix,Racing Point,Lance Stroll,Sergio Pérez,22,73,13,6,0.0,8.0,0,0,0
2020,13,Emilia Romagna Grand Prix,Racing Point,Sergio Pérez,Lance Stroll,30,186,6,13,8.0,0.0,1,1,1
2020,13,Emilia Romagna Grand Prix,Red Bull,Alexander Albon,Max Verstappen,24,33,,,,,,0,
2020,13,Emilia Romagna Grand Prix,Red Bull,Max Verstappen,Alexander Albon,23,114,,,,,,1,
2020,13,Emilia Romagna Grand Prix,Renault,Daniel Ricciardo,Esteban Ocon,31,183,,,,,,1,
2020,13,Emilia Romagna Grand Prix,Renault,Esteban Ocon,Daniel Ricciardo,24,62,,,,,,0,
2020,13,Emilia Romagna Grand Prix,Williams,George Russell,Nicholas Latifi,22,33,,,,,,1,
2020,13,Emilia Romagna Grand Prix,Williams,Nicholas Latifi,George Russell,25,12,,,,,,0,
2020,14,Turkish Grand Prix,Alfa Romeo,Antonio Giovinazzi,Kimi Räikkönen,26,36,,,,,,0,
2020,14,Turkish Grand Prix,Alfa Romeo,Kimi Räikkönen,Antonio Giovinazzi,41,327,,,,,,1,
2020,14,Turkish Grand Prix,AlphaTauri,Daniil Kvyat,Pierre Gasly,26,106,12,13,0.0,0.0,1,0,1
2020,14,Turkish Grand Prix,AlphaTauri,Pierre Gasly,Daniil Kvyat,24,60,13,12,0.0,0.0,0,1,1
2020,14,Turkish Grand Prix,Ferrari,Charles Leclerc,Sebastian Vettel,23,55,4,3,12.0,15.0,0,0,1
2020,14,Turkish Grand Prix,Ferrari,Sebastian Vettel,Charles Leclerc,33,253,3,4,15.0,12.0,1,1,1
2020,14,Turkish Grand Prix,Haas F1 Team,Kevin Magnussen,Romain Grosjean,28,115,,,,,,1,
2020,14,Turkish Grand Prix,Haas F1 Team,Romain Grosjean,Kevin Magnussen,34,177,,,,,,0,
2020,14,Turkish Grand Prix,McLaren,Carlos Sainz,Lando Norris,26,114,5,8,10.0,5.0,1,0,1
2020,14,Turkish Grand Prix,McLaren,Lando Norris,Carlos Sainz,21,33,8,5,5.0,10.0,0,1,0
2020,14,Turkish Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,35,263,1,14,25.0,0.0,1,1,1
2020,14,Turkish Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,31,152,14,1,0.0,25.0,0,0,0
2020,14,Turkish Grand Prix,Racing Point,Lance Stroll,Sergio Pérez,22,74,9,2,2.0,18.0,0,1,0
2020,14,Turkish Grand Prix,Racing Point,Sergio Pérez,Lance Stroll,30,187,2,9,18.0,2.0,1,0,1
2020,14,Turkish Grand Prix,Red Bull,Alexander Albon,Max Verstappen,24,34,7,6,6.0,8.0,0,0,1
2020,14,Turkish Grand Prix,Red Bull,Max Verstappen,Alexander Albon,23,115,6,7,8.0,6.0,1,1,1
2020,14,Turkish Grand Prix,Renault,Daniel Ricciardo,Esteban Ocon,31,184,10,11,1.0,0.0,1,1,1
2020,14,Turkish Grand Prix,Renault,Esteban Ocon,Daniel Ricciardo,24,63,11,10,0.0,1.0,0,0,1
2020,14,Turkish Grand Prix,Williams,George Russell,Nicholas Latifi,22,34,,,,,,1,
2020,14,Turkish Grand Prix,Williams,Nicholas Latifi,George Russell,25,13,,,,,,0,
2020,15,Bahrain Grand Prix,Alfa Romeo,Antonio Giovinazzi,Kimi Räikkönen,26,37,16,15,0.0,0.0,0,1,1
2020,15,Bahrain Grand Prix,Alfa Romeo,Kimi Räikkönen,Antonio Giovinazzi,41,328,15,16,0.0,0.0,1,0,1
2020,15,Bahrain Grand Prix,AlphaTauri,Daniil Kvyat,Pierre Gasly,26,107,11,6,0.0,8.0,0,0,0
2020,15,Bahrain Grand Prix,AlphaTauri,Pierre Gasly,Daniil Kvyat,24,61,6,11,8.0,0.0,1,1,1
2020,15,Bahrain Grand Prix,Ferrari,Charles Leclerc,Sebastian Vettel,23,56,10,13,1.0,0.0,1,0,1
2020,15,Bahrain Grand Prix,Ferrari,Sebastian Vettel,Charles Leclerc,33,254,13,10,0.0,1.0,0,1,0
2020,15,Bahrain Grand Prix,Haas F1 Team,Kevin Magnussen,Romain Grosjean,28,115,,,,,,1,
2020,15,Bahrain Grand Prix,Haas F1 Team,Romain Grosjean,Kevin Magnussen,34,178,,,,,,0,
2020,15,Bahrain Grand Prix,McLaren,Carlos Sainz,Lando Norris,26,115,5,4,10.0,12.0,0,0,1
2020,15,Bahrain Grand Prix,McLaren,Lando Norris,Carlos Sainz,21,34,4,5,12.0,10.0,1,1,1
2020,15,Bahrain Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,35,264,1,8,25.0,4.0,1,1,1
2020,15,Bahrain Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,31,153,8,1,4.0,25.0,0,0,0
2020,15,Bahrain Grand Prix,Racing Point,Lance Stroll,Sergio Pérez,22,75,,,,,,0,
2020,15,Bahrain Grand Prix,Racing Point,Sergio Pérez,Lance Stroll,30,188,,,,,,1,
2020,15,Bahrain Grand Prix,Red Bull,Alexander Albon,Max Verstappen,24,35,3,2,15.0,19.0,0,0,1
2020,15,Bahrain Grand Prix,Red Bull,Max Verstappen,Alexander Albon,23,116,2,3,19.0,15.0,1,1,1
2020,15,Bahrain Grand Prix,Renault,Daniel Ricciardo,Esteban Ocon,31,185,7,9,6.0,2.0,1,1,1
2020,15,Bahrain Grand Prix,Renault,Esteban Ocon,Daniel Ricciardo,24,64,9,7,2.0,6.0,0,0,0
2020,15,Bahrain Grand Prix,Williams,George Russell,Nicholas Latifi,22,35,12,14,0.0,0.0,1,1,1
2020,15,Bahrain Grand Prix,Williams,Nicholas Latifi,George Russell,25,14,14,12,0.0,0.0,0,0,0
2020,16,Sakhir Grand Prix,Alfa Romeo,Antonio Giovinazzi,Kimi Räikkönen,26,38,13,14,0.0,0.0,1,1,1
2020,16,Sakhir Grand Prix,Alfa Romeo,Kimi Räikkönen,Antonio Giovinazzi,41,329,14,13,0.0,0.0,0,0,1
2020,16,Sakhir Grand Prix,AlphaTauri,Daniil Kvyat,Pierre Gasly,26,108,7,11,6.0,0.0,1,1,1
2020,16,Sakhir Grand Prix,AlphaTauri,Pierre Gasly,Daniil Kvyat,24,62,11,7,0.0,6.0,0,0,0
2020,16,Sakhir Grand Prix,Ferrari,Charles Leclerc,Sebastian Vettel,23,57,,,,,,1,
2020,16,Sakhir Grand Prix,Ferrari,Sebastian Vettel,Charles Leclerc,33,255,,,,,,0,
2020,16,Sakhir Grand Prix,Haas F1 Team,Kevin Magnussen,Pietro Fittipaldi,28,116,15,17,0.0,0.0,1,1,1
2020,16,Sakhir Grand Prix,Haas F1 Team,Pietro Fittipaldi,Kevin Magnussen,24,0,17,15,0.0,0.0,0,0,0
2020,16,Sakhir Grand Prix,McLaren,Carlos Sainz,Lando Norris,26,116,4,10,12.0,1.0,1,1,1
2020,16,Sakhir Grand Prix,McLaren,Lando Norris,Carlos Sainz,21,35,10,4,1.0,12.0,0,0,0
2020,16,Sakhir Grand Prix,Mercedes,George Russell,Valtteri Bottas,22,36,9,8,3.0,4.0,0,0,1
2020,16,Sakhir Grand Prix,Mercedes,Valtteri Bottas,George Russell,31,154,8,9,4.0,3.0,1,1,1
2020,16,Sakhir Grand Prix,Racing Point,Lance Stroll,Sergio Pérez,22,76,3,1,15.0,25.0,0,0,0
2020,16,Sakhir Grand Prix,Racing Point,Sergio Pérez,Lance Stroll,30,189,1,3,25.0,15.0,1,1,1
2020,16,Sakhir Grand Prix,Red Bull,Alexander Albon,Max Verstappen,24,36,,,,,,0,
2020,16,Sakhir Grand Prix,Red Bull,Max Verstappen,Alexander Albon,23,117,,,,,,1,
2020,16,Sakhir Grand Prix,Renault,Daniel Ricciardo,Esteban Ocon,31,186,5,2,10.0,18.0,0,1,0
2020,16,Sakhir Grand Prix,Renault,Esteban Ocon,Daniel Ricciardo,24,65,2,5,18.0,10.0,1,0,1
2020,16,Sakhir Grand Prix,Williams,Jack Aitken,Nicholas Latifi,25,0,,,,,,0,
2020,16,Sakhir Grand Prix,Williams,Nicholas Latifi,Jack Aitken,25,15,,,,,,1,
2020,17,Abu Dhabi Grand Prix,Alfa Romeo,Antonio Giovinazzi,Kimi Räikkönen,26,39,16,12,0.0,0.0,0,1,0
2020,17,Abu Dhabi Grand Prix,Alfa Romeo,Kimi Räikkönen,Antonio Giovinazzi,41,330,12,16,0.0,0.0,1,0,1
2020,17,Abu Dhabi Grand Prix,AlphaTauri,Daniil Kvyat,Pierre Gasly,26,109,11,8,0.0,4.0,0,1,0
2020,17,Abu Dhabi Grand Prix,AlphaTauri,Pierre Gasly,Daniil Kvyat,24,63,8,11,4.0,0.0,1,0,1
2020,17,Abu Dhabi Grand Prix,Ferrari,Charles Leclerc,Sebastian Vettel,23,58,13,14,0.0,0.0,1,1,1
2020,17,Abu Dhabi Grand Prix,Ferrari,Sebastian Vettel,Charles Leclerc,33,256,14,13,0.0,0.0,0,0,1
2020,17,Abu Dhabi Grand Prix,Haas F1 Team,Kevin Magnussen,Pietro Fittipaldi,28,117,18,19,0.0,0.0,1,1,1
2020,17,Abu Dhabi Grand Prix,Haas F1 Team,Pietro Fittipaldi,Kevin Magnussen,24,1,19,18,0.0,0.0,0,0,1
2020,17,Abu Dhabi Grand Prix,McLaren,Carlos Sainz,Lando Norris,26,117,6,5,8.0,10.0,0,0,1
2020,17,Abu Dhabi Grand Prix,McLaren,Lando Norris,Carlos Sainz,21,36,5,6,10.0,8.0,1,1,1
2020,17,Abu Dhabi Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,35,265,3,2,15.0,18.0,0,0,1
2020,17,Abu Dhabi Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,31,155,2,3,18.0,15.0,1,1,1
2020,17,Abu Dhabi Grand Prix,Racing Point,Lance Stroll,Sergio Pérez,22,77,,,,,,1,
2020,17,Abu Dhabi Grand Prix,Racing Point,Sergio Pérez,Lance Stroll,30,190,,,,,,0,
2020,17,Abu Dhabi Grand Prix,Red Bull,Alexander Albon,Max Verstappen,24,37,4,1,12.0,25.0,0,0,0
2020,17,Abu Dhabi Grand Prix,Red Bull,Max Verstappen,Alexander Albon,23,118,1,4,25.0,12.0,1,1,1
2020,17,Abu Dhabi Grand Prix,Renault,Daniel Ricciardo,Esteban Ocon,31,187,7,9,7.0,2.0,1,0,1
2020,17,Abu Dhabi Grand Prix,Renault,Esteban Ocon,Daniel Ricciardo,24,66,9,7,2.0,7.0,0,1,0
2020,17,Abu Dhabi Grand Prix,Williams,George Russell,Nicholas Latifi,22,37,15,17,0.0,0.0,1,1,1
2020,17,Abu Dhabi Grand Prix,Williams,Nicholas Latifi,George Russell,25,16,17,15,0.0,0.0,0,0,0
2021,1,Bahrain Grand Prix,Alfa Romeo,Antonio Giovinazzi,Kimi Räikkönen,27,40,12,11,0.0,0.0,0,1,1
2021,1,Bahrain Grand Prix,Alfa Romeo,Kimi Räikkönen,Antonio Giovinazzi,41,331,11,12,0.0,0.0,1,0,1
2021,1,Bahrain Grand Prix,AlphaTauri,Pierre Gasly,Yuki Tsunoda,25,64,,,,,,1,
2021,1,Bahrain Grand Prix,AlphaTauri,Yuki Tsunoda,Pierre Gasly,20,0,,,,,,0,
2021,1,Bahrain Grand Prix,Alpine F1 Team,Esteban Ocon,Fernando Alonso,24,67,,,,,,0,
2021,1,Bahrain Grand Prix,Alpine F1 Team,Fernando Alonso,Esteban Ocon,39,312,,,,,,1,
2021,1,Bahrain Grand Prix,Aston Martin,Lance Stroll,Sebastian Vettel,22,78,10,15,1.0,0.0,1,1,1
2021,1,Bahrain Grand Prix,Aston Martin,Sebastian Vettel,Lance Stroll,33,257,15,10,0.0,1.0,0,0,0
2021,1,Bahrain Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,26,118,8,6,4.0,8.0,0,0,0
2021,1,Bahrain Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,23,59,6,8,8.0,4.0,1,1,1
2021,1,Bahrain Grand Prix,Haas F1 Team,Mick Schumacher,Nikita Mazepin,22,0,,,,,,1,
2021,1,Bahrain Grand Prix,Haas F1 Team,Nikita Mazepin,Mick Schumacher,22,0,,,,,,0,
2021,1,Bahrain Grand Prix,McLaren,Daniel Ricciardo,Lando Norris,31,188,7,4,6.0,12.0,0,1,0
2021,1,Bahrain Grand Prix,McLaren,Lando Norris,Daniel Ricciardo,21,37,4,7,12.0,6.0,1,0,1
2021,1,Bahrain Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,36,266,1,3,25.0,16.0,1,1,1
2021,1,Bahrain Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,31,156,3,1,16.0,25.0,0,0,0
2021,1,Bahrain Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,23,119,2,5,18.0,10.0,1,1,1
2021,1,Bahrain Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,31,191,5,2,10.0,18.0,0,0,0
2021,1,Bahrain Grand Prix,Williams,George Russell,Nicholas Latifi,23,38,,,,,,1,
2021,1,Bahrain Grand Prix,Williams,Nicholas Latifi,George Russell,25,17,,,,,,0,
2021,2,Emilia Romagna Grand Prix,Alfa Romeo,Antonio Giovinazzi,Kimi Räikkönen,27,41,14,13,0.0,0.0,0,0,1
2021,2,Emilia Romagna Grand Prix,Alfa Romeo,Kimi Räikkönen,Antonio Giovinazzi,41,332,13,14,0.0,0.0,1,1,1
2021,2,Emilia Romagna Grand Prix,AlphaTauri,Pierre Gasly,Yuki Tsunoda,25,65,7,12,6.0,0.0,1,,1
2021,2,Emilia Romagna Grand Prix,AlphaTauri,Yuki Tsunoda,Pierre Gasly,20,1,12,7,0.0,6.0,0,,0
2021,2,Emilia Romagna Grand Prix,Alpine F1 Team,Esteban Ocon,Fernando Alonso,24,68,9,10,2.0,1.0,1,1,1
2021,2,Emilia Romagna Grand Prix,Alpine F1 Team,Fernando Alonso,Esteban Ocon,39,313,10,9,1.0,2.0,0,0,1
2021,2,Emilia Romagna Grand Prix,Aston Martin,Lance Stroll,Sebastian Vettel,22,79,,,,,,1,
2021,2,Emilia Romagna Grand Prix,Aston Martin,Sebastian Vettel,Lance Stroll,33,258,,,,,,0,
2021,2,Emilia Romagna Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,26,119,5,4,10.0,12.0,0,0,1
2021,2,Emilia Romagna Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,23,60,4,5,12.0,10.0,1,1,1
2021,2,Emilia Romagna Grand Prix,Haas F1 Team,Mick Schumacher,Nikita Mazepin,22,1,16,17,0.0,0.0,1,1,1
2021,2,Emilia Romagna Grand Prix,Haas F1 Team,Nikita Mazepin,Mick Schumacher,22,1,17,16,0.0,0.0,0,0,1
2021,2,Emilia Romagna Grand Prix,McLaren,Daniel Ricciardo,Lando Norris,31,189,6,3,8.0,15.0,0,1,0
2021,2,Emilia Romagna Grand Prix,McLaren,Lando Norris,Daniel Ricciardo,21,38,3,6,15.0,8.0,1,0,1
2021,2,Emilia Romagna Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,36,267,,,,,,1,
2021,2,Emilia Romagna Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,31,157,,,,,,0,
2021,2,Emilia Romagna Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,23,120,1,11,25.0,0.0,1,0,1
2021,2,Emilia Romagna Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,31,192,11,1,0.0,25.0,0,1,0
2021,2,Emilia Romagna Grand Prix,Williams,George Russell,Nicholas Latifi,23,39,,,,,,1,
2021,2,Emilia Romagna Grand Prix,Williams,Nicholas Latifi,George Russell,25,18,,,,,,0,
2021,3,Portuguese Grand Prix,Alfa Romeo,Antonio Giovinazzi,Kimi Räikkönen,27,42,,,,,,1,
2021,3,Portuguese Grand Prix,Alfa Romeo,Kimi Räikkönen,Antonio Giovinazzi,41,333,,,,,,0,
2021,3,Portuguese Grand Prix,AlphaTauri,Pierre Gasly,Yuki Tsunoda,25,66,10,15,1.0,0.0,1,1,1
2021,3,Portuguese Grand Prix,AlphaTauri,Yuki Tsunoda,Pierre Gasly,20,2,15,10,0.0,1.0,0,0,0
2021,3,Portuguese Grand Prix,Alpine F1 Team,Esteban Ocon,Fernando Alonso,24,69,7,8,6.0,4.0,1,1,1
2021,3,Portuguese Grand Prix,Alpine F1 Team,Fernando Alonso,Esteban Ocon,39,314,8,7,4.0,6.0,0,0,1
2021,3,Portuguese Grand Prix,Aston Martin,Lance Stroll,Sebastian Vettel,22,80,14,13,0.0,0.0,0,0,1
2021,3,Portuguese Grand Prix,Aston Martin,Sebastian Vettel,Lance Stroll,33,259,13,14,0.0,0.0,1,1,1
2021,3,Portuguese Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,26,120,11,6,0.0,8.0,0,1,0
2021,3,Portuguese Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,23,61,6,11,8.0,0.0,1,0,1
2021,3,Portuguese Grand Prix,Haas F1 Team,Mick Schumacher,Nikita Mazepin,22,2,17,19,0.0,0.0,1,1,1
2021,3,Portuguese Grand Prix,Haas F1 Team,Nikita Mazepin,Mick Schumacher,22,2,19,17,0.0,0.0,0,0,0
2021,3,Portuguese Grand Prix,McLaren,Daniel Ricciardo,Lando Norris,31,190,9,5,2.0,10.0,0,0,0
2021,3,Portuguese Grand Prix,McLaren,Lando Norris,Daniel Ricciardo,21,39,5,9,10.0,2.0,1,1,1
2021,3,Portuguese Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,36,268,1,3,25.0,16.0,1,0,1
2021,3,Portuguese Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,31,158,3,1,16.0,25.0,0,1,0
2021,3,Portuguese Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,23,121,2,4,18.0,12.0,1,1,1
2021,3,Portuguese Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,31,193,4,2,12.0,18.0,0,0,0
2021,3,Portuguese Grand Prix,Williams,George Russell,Nicholas Latifi,23,40,16,18,0.0,0.0,1,1,1
2021,3,Portuguese Grand Prix,Williams,Nicholas Latifi,George Russell,25,19,18,16,0.0,0.0,0,0,0
2021,4,Spanish Grand Prix,Alfa Romeo,Antonio Giovinazzi,Kimi Räikkönen,27,43,15,12,0.0,0.0,0,1,0
2021,4,Spanish Grand Prix,Alfa Romeo,Kimi Räikkönen,Antonio Giovinazzi,41,334,12,15,0.0,0.0,1,0,1
2021,4,Spanish Grand Prix,AlphaTauri,Pierre Gasly,Yuki Tsunoda,25,67,,,,,,1,
2021,4,Spanish Grand Prix,AlphaTauri,Yuki Tsunoda,Pierre Gasly,20,3,,,,,,0,
2021,4,Spanish Grand Prix,Alpine F1 Team,Esteban Ocon,Fernando Alonso,24,70,9,17,2.0,0.0,1,1,1
2021,4,Spanish Grand Prix,Alpine F1 Team,Fernando Alonso,Esteban Ocon,39,315,17,9,0.0,2.0,0,0,0
2021,4,Spanish Grand Prix,Aston Martin,Lance Stroll,Sebastian Vettel,22,81,11,13,0.0,0.0,1,1,1
2021,4,Spanish Grand Prix,Aston Martin,Sebastian Vettel,Lance Stroll,33,260,13,11,0.0,0.0,0,0,0
2021,4,Spanish Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,26,121,7,4,6.0,12.0,0,0,0
2021,4,Spanish Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,23,62,4,7,12.0,6.0,1,1,1
2021,4,Spanish Grand Prix,Haas F1 Team,Mick Schumacher,Nikita Mazepin,22,3,18,19,0.0,0.0,1,1,1
2021,4,Spanish Grand Prix,Haas F1 Team,Nikita Mazepin,Mick Schumacher,22,3,19,18,0.0,0.0,0,0,1
2021,4,Spanish Grand Prix,McLaren,Daniel Ricciardo,Lando Norris,31,191,6,8,8.0,4.0,1,1,1
2021,4,Spanish Grand Prix,McLaren,Lando Norris,Daniel Ricciardo,21,40,8,6,4.0,8.0,0,0,0
2021,4,Spanish Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,36,269,1,3,25.0,15.0,1,1,1
2021,4,Spanish Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,31,159,3,1,15.0,25.0,0,0,0
2021,4,Spanish Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,23,122,2,5,19.0,10.0,1,1,1
2021,4,Spanish Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,31,194,5,2,10.0,19.0,0,0,0
2021,4,Spanish Grand Prix,Williams,George Russell,Nicholas Latifi,23,41,14,16,0.0,0.0,1,1,1
2021,4,Spanish Grand Prix,Williams,Nicholas Latifi,George Russell,25,20,16,14,0.0,0.0,0,0,0
2021,5,Monaco Grand Prix,Alfa Romeo,Antonio Giovinazzi,Kimi Räikkönen,27,44,10,11,1.0,0.0,1,1,1
2021,5,Monaco Grand Prix,Alfa Romeo,Kimi Räikkönen,Antonio Giovinazzi,41,335,11,10,0.0,1.0,0,0,1
2021,5,Monaco Grand Prix,AlphaTauri,Pierre Gasly,Yuki Tsunoda,25,68,6,16,8.0,0.0,1,1,1
2021,5,Monaco Grand Prix,AlphaTauri,Yuki Tsunoda,Pierre Gasly,21,4,16,6,0.0,8.0,0,0,0
2021,5,Monaco Grand Prix,Alpine F1 Team,Esteban Ocon,Fernando Alonso,24,71,9,13,2.0,0.0,1,1,1
2021,5,Monaco Grand Prix,Alpine F1 Team,Fernando Alonso,Esteban Ocon,39,316,13,9,0.0,2.0,0,0,0
2021,5,Monaco Grand Prix,Aston Martin,Lance Stroll,Sebastian Vettel,22,82,8,5,4.0,10.0,0,0,0
2021,5,Monaco Grand Prix,Aston Martin,Sebastian Vettel,Lance Stroll,33,261,5,8,10.0,4.0,1,1,1
2021,5,Monaco Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,26,122,,,,,,0,
2021,5,Monaco Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,23,63,,,,,,1,
2021,5,Monaco Grand Prix,Haas F1 Team,Mick Schumacher,Nikita Mazepin,22,4,18,17,0.0,0.0,0,,1
2021,5,Monaco Grand Prix,Haas F1 Team,Nikita Mazepin,Mick Schumacher,22,4,17,18,0.0,0.0,1,,1
2021,5,Monaco Grand Prix,McLaren,Daniel Ricciardo,Lando Norris,31,192,12,3,0.0,15.0,0,0,0
2021,5,Monaco Grand Prix,McLaren,Lando Norris,Daniel Ricciardo,21,41,3,12,15.0,0.0,1,1,1
2021,5,Monaco Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,36,270,,,,,,0,
2021,5,Monaco Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,31,160,,,,,,1,
2021,5,Monaco Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,23,123,1,4,25.0,12.0,1,1,1
2021,5,Monaco Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,31,195,4,1,12.0,25.0,0,0,0
2021,5,Monaco Grand Prix,Williams,George Russell,Nicholas Latifi,23,42,14,15,0.0,0.0,1,1,1
2021,5,Monaco Grand Prix,Williams,Nicholas Latifi,George Russell,25,21,15,14,0.0,0.0,0,0,1
2021,6,Azerbaijan Grand Prix,Alfa Romeo,Antonio Giovinazzi,Kimi Räikkönen,27,45,11,10,0.0,1.0,0,,1
2021,6,Azerbaijan Grand Prix,Alfa Romeo,Kimi Räikkönen,Antonio Giovinazzi,41,336,10,11,1.0,0.0,1,,1
2021,6,Azerbaijan Grand Prix,AlphaTauri,Pierre Gasly,Yuki Tsunoda,25,69,3,7,15.0,6.0,1,1,1
2021,6,Azerbaijan Grand Prix,AlphaTauri,Yuki Tsunoda,Pierre Gasly,21,5,7,3,6.0,15.0,0,0,0
2021,6,Azerbaijan Grand Prix,Alpine F1 Team,Esteban Ocon,Fernando Alonso,24,72,,,,,,0,
2021,6,Azerbaijan Grand Prix,Alpine F1 Team,Fernando Alonso,Esteban Ocon,39,317,,,,,,1,
2021,6,Azerbaijan Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,26,123,8,4,4.0,12.0,0,0,0
2021,6,Azerbaijan Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,23,63,4,8,12.0,4.0,1,1,1
2021,6,Azerbaijan Grand Prix,Haas F1 Team,Mick Schumacher,Nikita Mazepin,22,5,13,14,0.0,0.0,1,1,1
2021,6,Azerbaijan Grand Prix,Haas F1 Team,Nikita Mazepin,Mick Schumacher,22,5,14,13,0.0,0.0,0,0,1
2021,6,Azerbaijan Grand Prix,McLaren,Daniel Ricciardo,Lando Norris,31,193,9,5,2.0,10.0,0,0,0
2021,6,Azerbaijan Grand Prix,McLaren,Lando Norris,Daniel Ricciardo,21,42,5,9,10.0,2.0,1,1,1
2021,6,Azerbaijan Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,36,271,15,12,0.0,0.0,0,1,0
2021,6,Azerbaijan Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,31,161,12,15,0.0,0.0,1,0,1
2021,6,Azerbaijan Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,23,124,,,,,,1,
2021,6,Azerbaijan Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,31,196,,,,,,0,
2021,6,Azerbaijan Grand Prix,Williams,George Russell,Nicholas Latifi,23,43,,,,,,1,
2021,6,Azerbaijan Grand Prix,Williams,Nicholas Latifi,George Russell,25,22,,,,,,0,
2021,7,French Grand Prix,Alfa Romeo,Antonio Giovinazzi,Kimi Räikkönen,27,46,15,17,0.0,0.0,1,1,1
2021,7,French Grand Prix,Alfa Romeo,Kimi Räikkönen,Antonio Giovinazzi,41,337,17,15,0.0,0.0,0,0,0
2021,7,French Grand Prix,AlphaTauri,Pierre Gasly,Yuki Tsunoda,25,70,7,13,6.0,0.0,1,,1
2021,7,French Grand Prix,AlphaTauri,Yuki Tsunoda,Pierre Gasly,21,6,13,7,0.0,6.0,0,,0
2021,7,French Grand Prix,Alpine F1 Team,Esteban Ocon,Fernando Alonso,24,73,14,8,0.0,4.0,0,0,0
2021,7,French Grand Prix,Alpine F1 Team,Fernando Alonso,Esteban Ocon,39,318,8,14,4.0,0.0,1,1,1
2021,7,French Grand Prix,Aston Martin,Lance Stroll,Sebastian Vettel,22,84,10,9,1.0,2.0,0,,1
2021,7,French Grand Prix,Aston Martin,Sebastian Vettel,Lance Stroll,33,263,9,10,2.0,1.0,1,,1
2021,7,French Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,26,124,11,16,0.0,0.0,1,1,1
2021,7,French Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,23,64,16,11,0.0,0.0,0,0,0
2021,7,French Grand Prix,Haas F1 Team,Mick Schumacher,Nikita Mazepin,22,6,19,20,0.0,0.0,1,1,1
2021,7,French Grand Prix,Haas F1 Team,Nikita Mazepin,Mick Schumacher,22,6,20,19,0.0,0.0,0,0,1
2021,7,French Grand Prix,McLaren,Daniel Ricciardo,Lando Norris,31,194,6,5,8.0,10.0,0,0,1
2021,7,French Grand Prix,McLaren,Lando Norris,Daniel Ricciardo,21,43,5,6,10.0,8.0,1,1,1
2021,7,French Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,36,272,2,4,18.0,12.0,1,1,1
2021,7,French Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,31,162,4,2,12.0,18.0,0,0,0
2021,7,French Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,23,125,1,3,26.0,15.0,1,1,1
2021,7,French Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,31,197,3,1,15.0,26.0,0,0,0
2021,7,French Grand Prix,Williams,George Russell,Nicholas Latifi,23,44,12,18,0.0,0.0,1,1,1
2021,7,French Grand Prix,Williams,Nicholas Latifi,George Russell,25,23,18,12,0.0,0.0,0,0,0
2021,8,Styrian Grand Prix,Alfa Romeo,Antonio Giovinazzi,Kimi Räikkönen,27,47,15,11,0.0,0.0,0,1,0
2021,8,Styrian Grand Prix,Alfa Romeo,Kimi Räikkönen,Antonio Giovinazzi,41,338,11,15,0.0,0.0,1,0,1
2021,8,Styrian Grand Prix,AlphaTauri,Pierre Gasly,Yuki Tsunoda,25,71,,,,,,1,
2021,8,Styrian Grand Prix,AlphaTauri,Yuki Tsunoda,Pierre Gasly,21,7,,,,,,0,
2021,8,Styrian Grand Prix,Alpine F1 Team,Esteban Ocon,Fernando Alonso,24,74,14,9,0.0,2.0,0,0,0
2021,8,Styrian Grand Prix,Alpine F1 Team,Fernando Alonso,Esteban Ocon,39,319,9,14,2.0,0.0,1,1,1
2021,8,Styrian Grand Prix,Aston Martin,Lance Stroll,Sebastian Vettel,22,85,8,12,4.0,0.0,1,1,1
2021,8,Styrian Grand Prix,Aston Martin,Sebastian Vettel,Lance Stroll,33,264,12,8,0.0,4.0,0,0,0
2021,8,Styrian Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,26,125,6,7,8.0,6.0,1,0,1
2021,8,Styrian Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,23,65,7,6,6.0,8.0,0,1,1
2021,8,Styrian Grand Prix,Haas F1 Team,Mick Schumacher,Nikita Mazepin,22,7,16,18,0.0,0.0,1,1,1
2021,8,Styrian Grand Prix,Haas F1 Team,Nikita Mazepin,Mick Schumacher,22,7,18,16,0.0,0.0,0,0,0
2021,8,Styrian Grand Prix,McLaren,Daniel Ricciardo,Lando Norris,31,195,13,5,0.0,10.0,0,0,0
2021,8,Styrian Grand Prix,McLaren,Lando Norris,Daniel Ricciardo,21,44,5,13,10.0,0.0,1,1,1
2021,8,Styrian Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,36,273,2,3,19.0,15.0,1,0,1
2021,8,Styrian Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,31,163,3,2,15.0,19.0,0,1,1
2021,8,Styrian Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,23,126,1,4,25.0,12.0,1,1,1
2021,8,Styrian Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,31,198,4,1,12.0,25.0,0,0,0
2021,8,Styrian Grand Prix,Williams,George Russell,Nicholas Latifi,23,45,,,,,,1,
2021,8,Styrian Grand Prix,Williams,Nicholas Latifi,George Russell,25,24,,,,,,0,
2021,9,Austrian Grand Prix,Alfa Romeo,Antonio Giovinazzi,Kimi Räikkönen,27,48,14,15,0.0,0.0,1,1,1
2021,9,Austrian Grand Prix,Alfa Romeo,Kimi Räikkönen,Antonio Giovinazzi,41,339,15,14,0.0,0.0,0,0,1
2021,9,Austrian Grand Prix,AlphaTauri,Pierre Gasly,Yuki Tsunoda,25,72,9,12,2.0,0.0,1,1,1
2021,9,Austrian Grand Prix,AlphaTauri,Yuki Tsunoda,Pierre Gasly,21,8,12,9,0.0,2.0,0,0,0
2021,9,Austrian Grand Prix,Alpine F1 Team,Esteban Ocon,Fernando Alonso,24,75,,,,,,0,
2021,9,Austrian Grand Prix,Alpine F1 Team,Fernando Alonso,Esteban Ocon,39,320,,,,,,1,
2021,9,Austrian Grand Prix,Aston Martin,Lance Stroll,Sebastian Vettel,22,86,,,,,,0,
2021,9,Austrian Grand Prix,Aston Martin,Sebastian Vettel,Lance Stroll,34,265,,,,,,1,
2021,9,Austrian Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,26,126,5,8,10.0,4.0,1,1,1
2021,9,Austrian Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,23,66,8,5,4.0,10.0,0,0,0
2021,9,Austrian Grand Prix,Haas F1 Team,Mick Schumacher,Nikita Mazepin,22,8,18,19,0.0,0.0,1,1,1
2021,9,Austrian Grand Prix,Haas F1 Team,Nikita Mazepin,Mick Schumacher,22,8,19,18,0.0,0.0,0,0,1
2021,9,Austrian Grand Prix,McLaren,Daniel Ricciardo,Lando Norris,32,196,7,3,6.0,15.0,0,0,0
2021,9,Austrian Grand Prix,McLaren,Lando Norris,Daniel Ricciardo,21,45,3,7,15.0,6.0,1,1,1
2021,9,Austrian Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,36,274,4,2,12.0,18.0,0,1,0
2021,9,Austrian Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,31,164,2,4,18.0,12.0,1,0,1
2021,9,Austrian Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,23,127,1,6,26.0,8.0,1,1,1
2021,9,Austrian Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,31,199,6,1,8.0,26.0,0,0,0
2021,9,Austrian Grand Prix,Williams,George Russell,Nicholas Latifi,23,46,11,16,0.0,0.0,1,1,1
2021,9,Austrian Grand Prix,Williams,Nicholas Latifi,George Russell,26,25,16,11,0.0,0.0,0,0,0
2021,10,British Grand Prix,Alfa Romeo,Antonio Giovinazzi,Kimi Räikkönen,27,49,13,15,0.0,0.0,1,1,1
2021,10,British Grand Prix,Alfa Romeo,Kimi Räikkönen,Antonio Giovinazzi,41,340,15,13,0.0,0.0,0,0,0
2021,10,British Grand Prix,AlphaTauri,Pierre Gasly,Yuki Tsunoda,25,73,11,10,0.0,1.0,0,1,1
2021,10,British Grand Prix,AlphaTauri,Yuki Tsunoda,Pierre Gasly,21,9,10,11,1.0,0.0,1,0,1
2021,10,British Grand Prix,Alpine F1 Team,Esteban Ocon,Fernando Alonso,24,76,9,7,2.0,6.0,0,0,0
2021,10,British Grand Prix,Alpine F1 Team,Fernando Alonso,Esteban Ocon,39,321,7,9,6.0,2.0,1,1,1
2021,10,British Grand Prix,Aston Martin,Lance Stroll,Sebastian Vettel,22,87,,,,,,0,
2021,10,British Grand Prix,Aston Martin,Sebastian Vettel,Lance Stroll,34,266,,,,,,1,
2021,10,British Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,26,127,6,2,8.0,18.0,0,0,0
2021,10,British Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,23,67,2,6,18.0,8.0,1,1,1
2021,10,British Grand Prix,Haas F1 Team,Mick Schumacher,Nikita Mazepin,22,9,18,17,0.0,0.0,0,1,1
2021,10,British Grand Prix,Haas F1 Team,Nikita Mazepin,Mick Schumacher,22,9,17,18,0.0,0.0,1,0,1
2021,10,British Grand Prix,McLaren,Daniel Ricciardo,Lando Norris,32,197,5,4,10.0,12.0,0,0,1
2021,10,British Grand Prix,McLaren,Lando Norris,Daniel Ricciardo,21,46,4,5,12.0,10.0,1,1,1
2021,10,British Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,36,275,1,3,25.0,15.0,1,1,1
2021,10,British Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,31,165,3,1,15.0,25.0,0,0,0
2021,10,British Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,23,128,,,,,,1,
2021,10,British Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,31,200,,,,,,0,
2021,10,British Grand Prix,Williams,George Russell,Nicholas Latifi,23,47,12,14,0.0,0.0,1,1,1
2021,10,British Grand Prix,Williams,Nicholas Latifi,George Russell,26,26,14,12,0.0,0.0,0,0,0
2021,11,Hungarian Grand Prix,Alfa Romeo,Antonio Giovinazzi,Kimi Räikkönen,27,50,13,10,0.0,1.0,0,0,0
2021,11,Hungarian Grand Prix,Alfa Romeo,Kimi Räikkönen,Antonio Giovinazzi,41,341,10,13,1.0,0.0,1,1,1
2021,11,Hungarian Grand Prix,AlphaTauri,Pierre Gasly,Yuki Tsunoda,25,74,5,6,11.0,8.0,1,1,1
2021,11,Hungarian Grand Prix,AlphaTauri,Yuki Tsunoda,Pierre Gasly,21,10,6,5,8.0,11.0,0,0,1
2021,11,Hungarian Grand Prix,Alpine F1 Team,Esteban Ocon,Fernando Alonso,24,77,1,4,25.0,12.0,1,1,1
2021,11,Hungarian Grand Prix,Alpine F1 Team,Fernando Alonso,Esteban Ocon,40,322,4,1,12.0,25.0,0,0,0
2021,11,Hungarian Grand Prix,Aston Martin,Lance Stroll,Sebastian Vettel,22,88,,,,,,0,
2021,11,Hungarian Grand Prix,Aston Martin,Sebastian Vettel,Lance Stroll,34,267,,,,,,1,
2021,11,Hungarian Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,26,128,,,,,,0,
2021,11,Hungarian Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,23,68,,,,,,1,
2021,11,Hungarian Grand Prix,McLaren,Daniel Ricciardo,Lando Norris,32,198,,,,,,0,
2021,11,Hungarian Grand Prix,McLaren,Lando Norris,Daniel Ricciardo,21,47,,,,,,1,
2021,11,Hungarian Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,36,276,,,,,,1,
2021,11,Hungarian Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,31,166,,,,,,0,
2021,11,Hungarian Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,23,129,,,,,,1,
2021,11,Hungarian Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,31,201,,,,,,0,
2021,11,Hungarian Grand Prix,Williams,George Russell,Nicholas Latifi,23,48,8,7,4.0,6.0,0,1,1
2021,11,Hungarian Grand Prix,Williams,Nicholas Latifi,George Russell,26,27,7,8,6.0,4.0,1,0,1
2021,12,Belgian Grand Prix,Alfa Romeo,Antonio Giovinazzi,Kimi Räikkönen,27,51,13,18,0.0,0.0,1,1,1
2021,12,Belgian Grand Prix,Alfa Romeo,Kimi Räikkönen,Antonio Giovinazzi,41,342,18,13,0.0,0.0,0,0,0
2021,12,Belgian Grand Prix,AlphaTauri,Pierre Gasly,Yuki Tsunoda,25,75,6,15,4.0,0.0,1,1,1
2021,12,Belgian Grand Prix,AlphaTauri,Yuki Tsunoda,Pierre Gasly,21,11,15,6,0.0,4.0,0,0,0
2021,12,Belgian Grand Prix,Alpine F1 Team,Esteban Ocon,Fernando Alonso,24,78,7,11,3.0,0.0,1,1,1
2021,12,Belgian Grand Prix,Alpine F1 Team,Fernando Alonso,Esteban Ocon,40,323,11,7,0.0,3.0,0,0,0
2021,12,Belgian Grand Prix,Aston Martin,Lance Stroll,Sebastian Vettel,22,89,20,5,0.0,5.0,0,0,0
2021,12,Belgian Grand Prix,Aston Martin,Sebastian Vettel,Lance Stroll,34,268,5,20,5.0,0.0,1,1,1
2021,12,Belgian Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,26,129,10,8,0.5,2.0,0,0,0
2021,12,Belgian Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,23,69,8,10,2.0,0.5,1,1,1
2021,12,Belgian Grand Prix,Haas F1 Team,Mick Schumacher,Nikita Mazepin,22,11,16,17,0.0,0.0,1,1,1
2021,12,Belgian Grand Prix,Haas F1 Team,Nikita Mazepin,Mick Schumacher,22,11,17,16,0.0,0.0,0,0,1
2021,12,Belgian Grand Prix,McLaren,Daniel Ricciardo,Lando Norris,32,199,4,14,6.0,0.0,1,1,1
2021,12,Belgian Grand Prix,McLaren,Lando Norris,Daniel Ricciardo,21,48,14,4,0.0,6.0,0,0,0
2021,12,Belgian Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,36,277,3,12,7.5,0.0,1,1,1
2021,12,Belgian Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,32,167,12,3,0.0,7.5,0,0,0
2021,12,Belgian Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,23,130,1,19,12.5,0.0,1,1,1
2021,12,Belgian Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,31,202,19,1,0.0,12.5,0,0,0
2021,12,Belgian Grand Prix,Williams,George Russell,Nicholas Latifi,23,49,2,9,9.0,1.0,1,1,1
2021,12,Belgian Grand Prix,Williams,Nicholas Latifi,George Russell,26,28,9,2,1.0,9.0,0,0,0
2021,13,Dutch Grand Prix,Alfa Romeo,Antonio Giovinazzi,Robert Kubica,27,52,14,15,0.0,0.0,1,1,1
2021,13,Dutch Grand Prix,Alfa Romeo,Robert Kubica,Antonio Giovinazzi,36,97,15,14,0.0,0.0,0,0,1
2021,13,Dutch Grand Prix,AlphaTauri,Pierre Gasly,Yuki Tsunoda,25,76,,,,,,1,
2021,13,Dutch Grand Prix,AlphaTauri,Yuki Tsunoda,Pierre Gasly,21,12,,,,,,0,
2021,13,Dutch Grand Prix,Alpine F1 Team,Esteban Ocon,Fernando Alonso,24,79,9,6,2.0,8.0,0,1,0
2021,13,Dutch Grand Prix,Alpine F1 Team,Fernando Alonso,Esteban Ocon,40,324,6,9,8.0,2.0,1,0,1
2021,13,Dutch Grand Prix,Aston Martin,Lance Stroll,Sebastian Vettel,22,90,12,13,0.0,0.0,1,1,1
2021,13,Dutch Grand Prix,Aston Martin,Sebastian Vettel,Lance Stroll,34,269,13,12,0.0,0.0,0,0,1
2021,13,Dutch Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,27,130,7,5,6.0,10.0,0,0,0
2021,13,Dutch Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,23,70,5,7,10.0,6.0,1,1,1
2021,13,Dutch Grand Prix,Haas F1 Team,Mick Schumacher,Nikita Mazepin,22,12,,,,,,1,
2021,13,Dutch Grand Prix,Haas F1 Team,Nikita Mazepin,Mick Schumacher,22,12,,,,,,0,
2021,13,Dutch Grand Prix,McLaren,Daniel Ricciardo,Lando Norris,32,200,11,10,0.0,1.0,0,1,1
2021,13,Dutch Grand Prix,McLaren,Lando Norris,Daniel Ricciardo,21,49,10,11,1.0,0.0,1,0,1
2021,13,Dutch Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,36,278,2,3,19.0,15.0,1,1,1
2021,13,Dutch Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,32,168,3,2,15.0,19.0,0,0,1
2021,13,Dutch Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,23,131,1,8,25.0,4.0,1,1,1
2021,13,Dutch Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,31,203,8,1,4.0,25.0,0,0,0
2021,13,Dutch Grand Prix,Williams,George Russell,Nicholas Latifi,23,50,,,,,,1,
2021,13,Dutch Grand Prix,Williams,Nicholas Latifi,George Russell,26,29,,,,,,0,
2021,14,Italian Grand Prix,Alfa Romeo,Antonio Giovinazzi,Robert Kubica,27,53,13,14,0.0,0.0,1,1,1
2021,14,Italian Grand Prix,Alfa Romeo,Robert Kubica,Antonio Giovinazzi,36,98,14,13,0.0,0.0,0,0,1
2021,14,Italian Grand Prix,AlphaTauri,Pierre Gasly,Yuki Tsunoda,25,77,,,,,,1,
2021,14,Italian Grand Prix,AlphaTauri,Yuki Tsunoda,Pierre Gasly,21,13,,,,,,0,
2021,14,Italian Grand Prix,Alpine F1 Team,Esteban Ocon,Fernando Alonso,24,80,10,8,1.0,4.0,0,0,0
2021,14,Italian Grand Prix,Alpine F1 Team,Fernando Alonso,Esteban Ocon,40,325,8,10,4.0,1.0,1,1,1
2021,14,Italian Grand Prix,Aston Martin,Lance Stroll,Sebastian Vettel,22,91,7,12,6.0,0.0,1,0,1
2021,14,Italian Grand Prix,Aston Martin,Sebastian Vettel,Lance Stroll,34,270,12,7,0.0,6.0,0,1,0
2021,14,Italian Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,27,131,6,4,8.0,12.0,0,1,0
2021,14,Italian Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,23,71,4,6,12.0,8.0,1,0,1
2021,14,Italian Grand Prix,Haas F1 Team,Mick Schumacher,Nikita Mazepin,22,13,,,,,,1,
2021,14,Italian Grand Prix,Haas F1 Team,Nikita Mazepin,Mick Schumacher,22,13,,,,,,0,
2021,14,Italian Grand Prix,McLaren,Daniel Ricciardo,Lando Norris,32,201,1,2,26.0,18.0,1,0,1
2021,14,Italian Grand Prix,McLaren,Lando Norris,Daniel Ricciardo,21,50,2,1,18.0,26.0,0,1,1
2021,14,Italian Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,36,279,,,,,,0,
2021,14,Italian Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,32,169,,,,,,1,
2021,14,Italian Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,23,132,,,,,,1,
2021,14,Italian Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,31,204,,,,,,0,
2021,14,Italian Grand Prix,Williams,George Russell,Nicholas Latifi,23,51,9,11,2.0,0.0,1,1,1
2021,14,Italian Grand Prix,Williams,Nicholas Latifi,George Russell,26,30,11,9,0.0,2.0,0,0,0
2021,15,Russian Grand Prix,Alfa Romeo,Antonio Giovinazzi,Kimi Räikkönen,27,54,16,8,0.0,4.0,0,0,0
2021,15,Russian Grand Prix,Alfa Romeo,Kimi Räikkönen,Antonio Giovinazzi,41,343,8,16,4.0,0.0,1,1,1
2021,15,Russian Grand Prix,AlphaTauri,Pierre Gasly,Yuki Tsunoda,25,78,13,17,0.0,0.0,1,1,1
2021,15,Russian Grand Prix,AlphaTauri,Yuki Tsunoda,Pierre Gasly,21,13,17,13,0.0,0.0,0,0,0
2021,15,Russian Grand Prix,Alpine F1 Team,Esteban Ocon,Fernando Alonso,25,81,14,6,0.0,8.0,0,0,0
2021,15,Russian Grand Prix,Alpine F1 Team,Fernando Alonso,Esteban Ocon,40,326,6,14,8.0,0.0,1,1,1
2021,15,Russian Grand Prix,Aston Martin,Lance Stroll,Sebastian Vettel,22,92,11,12,0.0,0.0,1,1,1
2021,15,Russian Grand Prix,Aston Martin,Sebastian Vettel,Lance Stroll,34,271,12,11,0.0,0.0,0,0,1
2021,15,Russian Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,27,132,3,15,15.0,0.0,1,1,1
2021,15,Russian Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,23,72,15,3,0.0,15.0,0,0,0
2021,15,Russian Grand Prix,Haas F1 Team,Mick Schumacher,Nikita Mazepin,22,14,,,,,,1,
2021,15,Russian Grand Prix,Haas F1 Team,Nikita Mazepin,Mick Schumacher,22,14,,,,,,0,
2021,15,Russian Grand Prix,McLaren,Daniel Ricciardo,Lando Norris,32,202,4,7,12.0,7.0,1,0,1
2021,15,Russian Grand Prix,McLaren,Lando Norris,Daniel Ricciardo,21,51,7,4,7.0,12.0,0,1,0
2021,15,Russian Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,36,280,1,5,25.0,10.0,1,1,1
2021,15,Russian Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,32,170,5,1,10.0,25.0,0,0,0
2021,15,Russian Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,23,133,2,9,18.0,2.0,1,,1
2021,15,Russian Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,31,205,9,2,2.0,18.0,0,,0
2021,15,Russian Grand Prix,Williams,George Russell,Nicholas Latifi,23,52,,,,,,1,
2021,15,Russian Grand Prix,Williams,Nicholas Latifi,George Russell,26,31,,,,,,0,
2021,16,Turkish Grand Prix,Alfa Romeo,Antonio Giovinazzi,Kimi Räikkönen,27,55,11,12,0.0,0.0,1,1,1
2021,16,Turkish Grand Prix,Alfa Romeo,Kimi Räikkönen,Antonio Giovinazzi,41,344,12,11,0.0,0.0,0,0,1
2021,16,Turkish Grand Prix,AlphaTauri,Pierre Gasly,Yuki Tsunoda,25,79,6,14,8.0,0.0,1,1,1
2021,16,Turkish Grand Prix,AlphaTauri,Yuki Tsunoda,Pierre Gasly,21,14,14,6,0.0,8.0,0,0,0
2021,16,Turkish Grand Prix,Alpine F1 Team,Esteban Ocon,Fernando Alonso,25,82,10,16,1.0,0.0,1,0,1
2021,16,Turkish Grand Prix,Alpine F1 Team,Fernando Alonso,Esteban Ocon,40,327,16,10,0.0,1.0,0,1,0
2021,16,Turkish Grand Prix,Aston Martin,Lance Stroll,Sebastian Vettel,22,93,9,18,2.0,0.0,1,1,1
2021,16,Turkish Grand Prix,Aston Martin,Sebastian Vettel,Lance Stroll,34,272,18,9,0.0,2.0,0,0,0
2021,16,Turkish Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,27,133,8,4,4.0,12.0,0,0,0
2021,16,Turkish Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,23,73,4,8,12.0,4.0,1,1,1
2021,16,Turkish Grand Prix,Haas F1 Team,Mick Schumacher,Nikita Mazepin,22,15,19,20,0.0,0.0,1,1,1
2021,16,Turkish Grand Prix,Haas F1 Team,Nikita Mazepin,Mick Schumacher,22,15,20,19,0.0,0.0,0,0,1
2021,16,Turkish Grand Prix,McLaren,Daniel Ricciardo,Lando Norris,32,203,13,7,0.0,6.0,0,0,0
2021,16,Turkish Grand Prix,McLaren,Lando Norris,Daniel Ricciardo,21,52,7,13,6.0,0.0,1,1,1
2021,16,Turkish Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,36,281,5,1,10.0,26.0,0,1,0
2021,16,Turkish Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,32,171,1,5,26.0,10.0,1,0,1
2021,16,Turkish Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,24,134,2,3,18.0,15.0,1,1,1
2021,16,Turkish Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,31,206,3,2,15.0,18.0,0,0,1
2021,16,Turkish Grand Prix,Williams,George Russell,Nicholas Latifi,23,53,15,17,0.0,0.0,1,1,1
2021,16,Turkish Grand Prix,Williams,Nicholas Latifi,George Russell,26,32,17,15,0.0,0.0,0,0,0
2021,17,United States Grand Prix,Alfa Romeo,Antonio Giovinazzi,Kimi Räikkönen,27,56,11,13,0.0,0.0,1,1,1
2021,17,United States Grand Prix,Alfa Romeo,Kimi Räikkönen,Antonio Giovinazzi,42,345,13,11,0.0,0.0,0,0,0
2021,17,United States Grand Prix,AlphaTauri,Pierre Gasly,Yuki Tsunoda,25,80,,,,,,1,
2021,17,United States Grand Prix,AlphaTauri,Yuki Tsunoda,Pierre Gasly,21,15,,,,,,0,
2021,17,United States Grand Prix,Alpine F1 Team,Esteban Ocon,Fernando Alonso,25,83,,,,,,1,
2021,17,United States Grand Prix,Alpine F1 Team,Fernando Alonso,Esteban Ocon,40,328,,,,,,0,
2021,17,United States Grand Prix,Aston Martin,Lance Stroll,Sebastian Vettel,22,94,12,10,0.0,1.0,0,0,0
2021,17,United States Grand Prix,Aston Martin,Sebastian Vettel,Lance Stroll,34,273,10,12,1.0,0.0,1,1,1
2021,17,United States Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,27,134,7,4,6.0,12.0,0,0,0
2021,17,United States Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,24,74,4,7,12.0,6.0,1,1,1
2021,17,United States Grand Prix,Haas F1 Team,Mick Schumacher,Nikita Mazepin,22,16,16,17,0.0,0.0,1,1,1
2021,17,United States Grand Prix,Haas F1 Team,Nikita Mazepin,Mick Schumacher,22,16,17,16,0.0,0.0,0,0,1
2021,17,United States Grand Prix,McLaren,Daniel Ricciardo,Lando Norris,32,204,5,8,10.0,4.0,1,1,1
2021,17,United States Grand Prix,McLaren,Lando Norris,Daniel Ricciardo,21,53,8,5,4.0,10.0,0,0,0
2021,17,United States Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,36,282,2,6,19.0,8.0,1,1,1
2021,17,United States Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,32,172,6,2,8.0,19.0,0,0,0
2021,17,United States Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,24,135,1,3,25.0,15.0,1,1,1
2021,17,United States Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,31,207,3,1,15.0,25.0,0,0,0
2021,17,United States Grand Prix,Williams,George Russell,Nicholas Latifi,23,54,14,15,0.0,0.0,1,1,1
2021,17,United States Grand Prix,Williams,Nicholas Latifi,George Russell,26,33,15,14,0.0,0.0,0,0,1
2021,18,Mexico City Grand Prix,Alfa Romeo,Antonio Giovinazzi,Kimi Räikkönen,27,57,11,8,0.0,4.0,0,0,0
2021,18,Mexico City Grand Prix,Alfa Romeo,Kimi Räikkönen,Antonio Giovinazzi,42,346,8,11,4.0,0.0,1,1,1
2021,18,Mexico City Grand Prix,AlphaTauri,Pierre Gasly,Yuki Tsunoda,25,81,,,,,,1,
2021,18,Mexico City Grand Prix,AlphaTauri,Yuki Tsunoda,Pierre Gasly,21,16,,,,,,0,
2021,18,Mexico City Grand Prix,Alpine F1 Team,Esteban Ocon,Fernando Alonso,25,84,13,9,0.0,2.0,0,1,0
2021,18,Mexico City Grand Prix,Alpine F1 Team,Fernando Alonso,Esteban Ocon,40,329,9,13,2.0,0.0,1,0,1
2021,18,Mexico City Grand Prix,Aston Martin,Lance Stroll,Sebastian Vettel,23,95,14,7,0.0,6.0,0,0,0
2021,18,Mexico City Grand Prix,Aston Martin,Sebastian Vettel,Lance Stroll,34,274,7,14,6.0,0.0,1,1,1
2021,18,Mexico City Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,27,135,6,5,8.0,10.0,0,1,1
2021,18,Mexico City Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,24,75,5,6,10.0,8.0,1,0,1
2021,18,Mexico City Grand Prix,Haas F1 Team,Mick Schumacher,Nikita Mazepin,22,17,,,,,,1,
2021,18,Mexico City Grand Prix,Haas F1 Team,Nikita Mazepin,Mick Schumacher,22,17,,,,,,0,
2021,18,Mexico City Grand Prix,McLaren,Daniel Ricciardo,Lando Norris,32,205,12,10,0.0,1.0,0,1,0
2021,18,Mexico City Grand Prix,McLaren,Lando Norris,Daniel Ricciardo,21,54,10,12,1.0,0.0,1,0,1
2021,18,Mexico City Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,36,283,2,15,18.0,0.0,1,0,1
2021,18,Mexico City Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,32,173,15,2,0.0,18.0,0,1,0
2021,18,Mexico City Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,24,136,1,3,25.0,15.0,1,1,1
2021,18,Mexico City Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,31,208,3,1,15.0,25.0,0,0,0
2021,18,Mexico City Grand Prix,Williams,George Russell,Nicholas Latifi,23,55,16,17,0.0,0.0,1,1,1
2021,18,Mexico City Grand Prix,Williams,Nicholas Latifi,George Russell,26,34,17,16,0.0,0.0,0,0,1
2021,19,São Paulo Grand Prix,Alfa Romeo,Antonio Giovinazzi,Kimi Räikkönen,27,58,14,12,0.0,0.0,0,0,0
2021,19,São Paulo Grand Prix,Alfa Romeo,Kimi Räikkönen,Antonio Giovinazzi,42,347,12,14,0.0,0.0,1,1,1
2021,19,São Paulo Grand Prix,AlphaTauri,Pierre Gasly,Yuki Tsunoda,25,82,7,15,6.0,0.0,1,1,1
2021,19,São Paulo Grand Prix,AlphaTauri,Yuki Tsunoda,Pierre Gasly,21,17,15,7,0.0,6.0,0,0,0
2021,19,São Paulo Grand Prix,Alpine F1 Team,Esteban Ocon,Fernando Alonso,25,85,8,9,4.0,2.0,1,0,1
2021,19,São Paulo Grand Prix,Alpine F1 Team,Fernando Alonso,Esteban Ocon,40,330,9,8,2.0,4.0,0,1,1
2021,19,São Paulo Grand Prix,Aston Martin,Lance Stroll,Sebastian Vettel,23,96,,,,,,0,
2021,19,São Paulo Grand Prix,Aston Martin,Sebastian Vettel,Lance Stroll,34,275,,,,,,1,
2021,19,São Paulo Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,27,136,6,5,8.0,10.0,0,1,1
2021,19,São Paulo Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,24,76,5,6,10.0,8.0,1,0,1
2021,19,São Paulo Grand Prix,Haas F1 Team,Mick Schumacher,Nikita Mazepin,22,18,18,17,0.0,0.0,0,1,1
2021,19,São Paulo Grand Prix,Haas F1 Team,Nikita Mazepin,Mick Schumacher,22,18,17,18,0.0,0.0,1,0,1
2021,19,São Paulo Grand Prix,McLaren,Daniel Ricciardo,Lando Norris,32,206,,,,,,0,
2021,19,São Paulo Grand Prix,McLaren,Lando Norris,Daniel Ricciardo,22,55,,,,,,1,
2021,19,São Paulo Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,36,284,1,3,25.0,15.0,1,1,1
2021,19,São Paulo Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,32,174,3,1,15.0,25.0,0,0,0
2021,19,São Paulo Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,24,137,2,4,18.0,13.0,1,1,1
2021,19,São Paulo Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,31,209,4,2,13.0,18.0,0,0,0
2021,19,São Paulo Grand Prix,Williams,George Russell,Nicholas Latifi,23,56,13,16,0.0,0.0,1,0,1
2021,19,São Paulo Grand Prix,Williams,Nicholas Latifi,George Russell,26,35,16,13,0.0,0.0,0,1,0
2021,20,Qatar Grand Prix,Alfa Romeo,Antonio Giovinazzi,Kimi Räikkönen,27,59,15,14,0.0,0.0,0,0,1
2021,20,Qatar Grand Prix,Alfa Romeo,Kimi Räikkönen,Antonio Giovinazzi,42,348,14,15,0.0,0.0,1,1,1
2021,20,Qatar Grand Prix,AlphaTauri,Pierre Gasly,Yuki Tsunoda,25,83,11,13,0.0,0.0,1,1,1
2021,20,Qatar Grand Prix,AlphaTauri,Yuki Tsunoda,Pierre Gasly,21,18,13,11,0.0,0.0,0,0,0
2021,20,Qatar Grand Prix,Alpine F1 Team,Esteban Ocon,Fernando Alonso,25,86,5,3,10.0,15.0,0,0,0
2021,20,Qatar Grand Prix,Alpine F1 Team,Fernando Alonso,Esteban Ocon,40,331,3,5,15.0,10.0,1,1,1
2021,20,Qatar Grand Prix,Aston Martin,Lance Stroll,Sebastian Vettel,23,97,6,10,8.0,1.0,1,0,1
2021,20,Qatar Grand Prix,Aston Martin,Sebastian Vettel,Lance Stroll,34,276,10,6,1.0,8.0,0,1,0
2021,20,Qatar Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,27,137,7,8,6.0,4.0,1,1,1
2021,20,Qatar Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,24,77,8,7,4.0,6.0,0,0,1
2021,20,Qatar Grand Prix,Haas F1 Team,Mick Schumacher,Nikita Mazepin,22,19,16,18,0.0,0.0,1,1,1
2021,20,Qatar Grand Prix,Haas F1 Team,Nikita Mazepin,Mick Schumacher,22,19,18,16,0.0,0.0,0,0,0
2021,20,Qatar Grand Prix,McLaren,Daniel Ricciardo,Lando Norris,32,207,12,9,0.0,2.0,0,0,0
2021,20,Qatar Grand Prix,McLaren,Lando Norris,Daniel Ricciardo,22,56,9,12,2.0,0.0,1,1,1
2021,20,Qatar Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,36,285,,,,,,1,
2021,20,Qatar Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,32,175,,,,,,0,
2021,20,Qatar Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,24,138,2,4,19.0,12.0,1,1,1
2021,20,Qatar Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,31,210,4,2,12.0,19.0,0,0,0
2021,20,Qatar Grand Prix,Williams,George Russell,Nicholas Latifi,23,57,,,,,,1,
2021,20,Qatar Grand Prix,Williams,Nicholas Latifi,George Russell,26,36,,,,,,0,
2021,21,Saudi Arabian Grand Prix,Alfa Romeo,Antonio Giovinazzi,Kimi Räikkönen,27,60,9,15,2.0,0.0,1,1,1
2021,21,Saudi Arabian Grand Prix,Alfa Romeo,Kimi Räikkönen,Antonio Giovinazzi,42,349,15,9,0.0,2.0,0,0,0
2021,21,Saudi Arabian Grand Prix,AlphaTauri,Pierre Gasly,Yuki Tsunoda,25,84,6,14,8.0,0.0,1,1,1
2021,21,Saudi Arabian Grand Prix,AlphaTauri,Yuki Tsunoda,Pierre Gasly,21,19,14,6,0.0,8.0,0,0,0
2021,21,Saudi Arabian Grand Prix,Alpine F1 Team,Esteban Ocon,Fernando Alonso,25,87,4,13,12.0,0.0,1,1,1
2021,21,Saudi Arabian Grand Prix,Alpine F1 Team,Fernando Alonso,Esteban Ocon,40,332,13,4,0.0,12.0,0,0,0
2021,21,Saudi Arabian Grand Prix,Aston Martin,Lance Stroll,Sebastian Vettel,23,98,,,,,,0,
2021,21,Saudi Arabian Grand Prix,Aston Martin,Sebastian Vettel,Lance Stroll,34,277,,,,,,1,
2021,21,Saudi Arabian Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,27,138,8,7,4.0,6.0,0,0,1
2021,21,Saudi Arabian Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,24,78,7,8,6.0,4.0,1,1,1
2021,21,Saudi Arabian Grand Prix,Haas F1 Team,Mick Schumacher,Nikita Mazepin,22,20,,,,,,1,
2021,21,Saudi Arabian Grand Prix,Haas F1 Team,Nikita Mazepin,Mick Schumacher,22,20,,,,,,0,
2021,21,Saudi Arabian Grand Prix,McLaren,Daniel Ricciardo,Lando Norris,32,208,5,10,10.0,1.0,1,0,1
2021,21,Saudi Arabian Grand Prix,McLaren,Lando Norris,Daniel Ricciardo,22,57,10,5,1.0,10.0,0,1,0
2021,21,Saudi Arabian Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,36,286,1,3,26.0,15.0,1,1,1
2021,21,Saudi Arabian Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,32,176,3,1,15.0,26.0,0,0,0
2021,21,Saudi Arabian Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,24,139,,,,,,1,
2021,21,Saudi Arabian Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,31,211,,,,,,0,
2021,21,Saudi Arabian Grand Prix,Williams,George Russell,Nicholas Latifi,23,58,,,,,,1,
2021,21,Saudi Arabian Grand Prix,Williams,Nicholas Latifi,George Russell,26,37,,,,,,0,
2021,22,Abu Dhabi Grand Prix,Alfa Romeo,Antonio Giovinazzi,Kimi Räikkönen,27,61,,,,,,1,
2021,22,Abu Dhabi Grand Prix,Alfa Romeo,Kimi Räikkönen,Antonio Giovinazzi,42,350,,,,,,0,
2021,22,Abu Dhabi Grand Prix,AlphaTauri,Pierre Gasly,Yuki Tsunoda,25,85,5,4,10.0,12.0,0,0,1
2021,22,Abu Dhabi Grand Prix,AlphaTauri,Yuki Tsunoda,Pierre Gasly,21,20,4,5,12.0,10.0,1,1,1
2021,22,Abu Dhabi Grand Prix,Alpine F1 Team,Esteban Ocon,Fernando Alonso,25,88,9,8,2.0,4.0,0,1,1
2021,22,Abu Dhabi Grand Prix,Alpine F1 Team,Fernando Alonso,Esteban Ocon,40,333,8,9,4.0,2.0,1,0,1
2021,22,Abu Dhabi Grand Prix,Aston Martin,Lance Stroll,Sebastian Vettel,23,99,13,11,0.0,0.0,0,1,0
2021,22,Abu Dhabi Grand Prix,Aston Martin,Sebastian Vettel,Lance Stroll,34,278,11,13,0.0,0.0,1,0,1
2021,22,Abu Dhabi Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,27,139,3,10,15.0,1.0,1,1,1
2021,22,Abu Dhabi Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,24,79,10,3,1.0,15.0,0,0,0
2021,22,Abu Dhabi Grand Prix,Haas F1 Team,Mick Schumacher,Nikita Mazepin,22,21,,,,,,1,
2021,22,Abu Dhabi Grand Prix,Haas F1 Team,Nikita Mazepin,Mick Schumacher,22,21,,,,,,0,
2021,22,Abu Dhabi Grand Prix,McLaren,Daniel Ricciardo,Lando Norris,32,209,12,7,0.0,6.0,0,0,0
2021,22,Abu Dhabi Grand Prix,McLaren,Lando Norris,Daniel Ricciardo,22,58,7,12,6.0,0.0,1,1,1
2021,22,Abu Dhabi Grand Prix,Mercedes,Lewis Hamilton,Valtteri Bottas,36,287,2,6,18.0,8.0,1,1,1
2021,22,Abu Dhabi Grand Prix,Mercedes,Valtteri Bottas,Lewis Hamilton,32,177,6,2,8.0,18.0,0,0,0
2021,22,Abu Dhabi Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,24,140,,,,,,1,
2021,22,Abu Dhabi Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,31,212,,,,,,0,
2021,22,Abu Dhabi Grand Prix,Williams,George Russell,Nicholas Latifi,23,59,,,,,,0,
2021,22,Abu Dhabi Grand Prix,Williams,Nicholas Latifi,George Russell,26,38,,,,,,1,
2022,1,Bahrain Grand Prix,Alfa Romeo,Guanyu Zhou,Valtteri Bottas,22,0,10,6,1.0,8.0,0,0,0
2022,1,Bahrain Grand Prix,Alfa Romeo,Valtteri Bottas,Guanyu Zhou,32,178,6,10,8.0,1.0,1,1,1
2022,1,Bahrain Grand Prix,AlphaTauri,Pierre Gasly,Yuki Tsunoda,26,86,,,,,,1,
2022,1,Bahrain Grand Prix,AlphaTauri,Yuki Tsunoda,Pierre Gasly,21,21,,,,,,0,
2022,1,Bahrain Grand Prix,Alpine F1 Team,Esteban Ocon,Fernando Alonso,25,89,7,9,6.0,2.0,1,0,1
2022,1,Bahrain Grand Prix,Alpine F1 Team,Fernando Alonso,Esteban Ocon,40,334,9,7,2.0,6.0,0,1,0
2022,1,Bahrain Grand Prix,Aston Martin,Lance Stroll,Nico Hülkenberg,23,100,12,17,0.0,0.0,1,0,1
2022,1,Bahrain Grand Prix,Aston Martin,Nico Hülkenberg,Lance Stroll,34,179,17,12,0.0,0.0,0,1,0
2022,1,Bahrain Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,27,140,2,1,18.0,26.0,0,0,1
2022,1,Bahrain Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,24,80,1,2,26.0,18.0,1,1,1
2022,1,Bahrain Grand Prix,Haas F1 Team,Kevin Magnussen,Mick Schumacher,29,118,5,11,10.0,0.0,1,1,1
2022,1,Bahrain Grand Prix,Haas F1 Team,Mick Schumacher,Kevin Magnussen,22,22,11,5,0.0,10.0,0,0,0
2022,1,Bahrain Grand Prix,McLaren,Daniel Ricciardo,Lando Norris,32,210,14,15,0.0,0.0,1,0,1
2022,1,Bahrain Grand Prix,McLaren,Lando Norris,Daniel Ricciardo,22,59,15,14,0.0,0.0,0,1,1
2022,1,Bahrain Grand Prix,Mercedes,George Russell,Lewis Hamilton,24,60,4,3,12.0,15.0,0,0,1
2022,1,Bahrain Grand Prix,Mercedes,Lewis Hamilton,George Russell,37,288,3,4,15.0,12.0,1,1,1
2022,1,Bahrain Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,24,141,,,,,,1,
2022,1,Bahrain Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,32,213,,,,,,0,
2022,1,Bahrain Grand Prix,Williams,Alexander Albon,Nicholas Latifi,25,38,13,16,0.0,0.0,1,1,1
2022,1,Bahrain Grand Prix,Williams,Nicholas Latifi,Alexander Albon,26,39,16,13,0.0,0.0,0,0,0
2022,2,Saudi Arabian Grand Prix,Alfa Romeo,Guanyu Zhou,Valtteri Bottas,22,1,,,,,,0,
2022,2,Saudi Arabian Grand Prix,Alfa Romeo,Valtteri Bottas,Guanyu Zhou,32,179,,,,,,1,
2022,2,Saudi Arabian Grand Prix,Alpine F1 Team,Esteban Ocon,Fernando Alonso,25,90,,,,,,1,
2022,2,Saudi Arabian Grand Prix,Alpine F1 Team,Fernando Alonso,Esteban Ocon,40,335,,,,,,0,
2022,2,Saudi Arabian Grand Prix,Aston Martin,Lance Stroll,Nico Hülkenberg,23,101,13,12,0.0,0.0,0,1,1
2022,2,Saudi Arabian Grand Prix,Aston Martin,Nico Hülkenberg,Lance Stroll,34,180,12,13,0.0,0.0,1,0,1
2022,2,Saudi Arabian Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,27,141,3,2,15.0,19.0,0,0,1
2022,2,Saudi Arabian Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,24,81,2,3,19.0,15.0,1,1,1
2022,2,Saudi Arabian Grand Prix,Haas F1 Team,Kevin Magnussen,Mick Schumacher,29,119,,,,,,1,
2022,2,Saudi Arabian Grand Prix,Haas F1 Team,Mick Schumacher,Kevin Magnussen,23,23,,,,,,0,
2022,2,Saudi Arabian Grand Prix,McLaren,Daniel Ricciardo,Lando Norris,32,211,,,,,,0,
2022,2,Saudi Arabian Grand Prix,McLaren,Lando Norris,Daniel Ricciardo,22,60,,,,,,1,
2022,2,Saudi Arabian Grand Prix,Mercedes,George Russell,Lewis Hamilton,24,61,5,10,10.0,1.0,1,1,1
2022,2,Saudi Arabian Grand Prix,Mercedes,Lewis Hamilton,George Russell,37,289,10,5,1.0,10.0,0,0,0
2022,2,Saudi Arabian Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,24,142,1,4,25.0,12.0,1,0,1
2022,2,Saudi Arabian Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,32,214,4,1,12.0,25.0,0,1,0
2022,2,Saudi Arabian Grand Prix,Williams,Alexander Albon,Nicholas Latifi,26,39,,,,,,1,
2022,2,Saudi Arabian Grand Prix,Williams,Nicholas Latifi,Alexander Albon,26,40,,,,,,0,
2022,3,Australian Grand Prix,Alfa Romeo,Guanyu Zhou,Valtteri Bottas,22,2,11,8,0.0,4.0,0,0,0
2022,3,Australian Grand Prix,Alfa Romeo,Valtteri Bottas,Guanyu Zhou,32,180,8,11,4.0,0.0,1,1,1
2022,3,Australian Grand Prix,AlphaTauri,Pierre Gasly,Yuki Tsunoda,26,88,9,15,2.0,0.0,1,1,1
2022,3,Australian Grand Prix,AlphaTauri,Yuki Tsunoda,Pierre Gasly,21,23,15,9,0.0,2.0,0,0,0
2022,3,Australian Grand Prix,Alpine F1 Team,Esteban Ocon,Fernando Alonso,25,91,7,17,6.0,0.0,1,1,1
2022,3,Australian Grand Prix,Alpine F1 Team,Fernando Alonso,Esteban Ocon,40,336,17,7,0.0,6.0,0,0,0
2022,3,Australian Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,27,142,,,,,,0,
2022,3,Australian Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,24,82,,,,,,1,
2022,3,Australian Grand Prix,Haas F1 Team,Kevin Magnussen,Mick Schumacher,29,120,14,13,0.0,0.0,0,0,1
2022,3,Australian Grand Prix,Haas F1 Team,Mick Schumacher,Kevin Magnussen,23,23,13,14,0.0,0.0,1,1,1
2022,3,Australian Grand Prix,McLaren,Daniel Ricciardo,Lando Norris,32,212,6,5,8.0,10.0,0,0,1
2022,3,Australian Grand Prix,McLaren,Lando Norris,Daniel Ricciardo,22,61,5,6,10.0,8.0,1,1,1
2022,3,Australian Grand Prix,Mercedes,George Russell,Lewis Hamilton,24,62,3,4,15.0,12.0,1,0,1
2022,3,Australian Grand Prix,Mercedes,Lewis Hamilton,George Russell,37,290,4,3,12.0,15.0,0,1,1
2022,3,Australian Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,24,143,,,,,,1,
2022,3,Australian Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,32,215,,,,,,0,
2022,3,Australian Grand Prix,Williams,Alexander Albon,Nicholas Latifi,26,40,10,16,1.0,0.0,1,1,1
2022,3,Australian Grand Prix,Williams,Nicholas Latifi,Alexander Albon,26,41,16,10,0.0,1.0,0,0,0
2022,4,Emilia Romagna Grand Prix,Alfa Romeo,Guanyu Zhou,Valtteri Bottas,22,3,15,5,0.0,10.0,0,0,0
2022,4,Emilia Romagna Grand Prix,Alfa Romeo,Valtteri Bottas,Guanyu Zhou,32,181,5,15,10.0,0.0,1,1,1
2022,4,Emilia Romagna Grand Prix,AlphaTauri,Pierre Gasly,Yuki Tsunoda,26,89,12,7,0.0,6.0,0,0,0
2022,4,Emilia Romagna Grand Prix,AlphaTauri,Yuki Tsunoda,Pierre Gasly,21,24,7,12,6.0,0.0,1,1,1
2022,4,Emilia Romagna Grand Prix,Alpine F1 Team,Esteban Ocon,Fernando Alonso,25,92,,,,,,0,
2022,4,Emilia Romagna Grand Prix,Alpine F1 Team,Fernando Alonso,Esteban Ocon,40,337,,,,,,1,
2022,4,Emilia Romagna Grand Prix,Aston Martin,Lance Stroll,Sebastian Vettel,23,103,10,8,1.0,4.0,0,0,0
2022,4,Emilia Romagna Grand Prix,Aston Martin,Sebastian Vettel,Lance Stroll,34,280,8,10,4.0,1.0,1,1,1
2022,4,Emilia Romagna Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,27,143,,,,,,0,
2022,4,Emilia Romagna Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,24,83,,,,,,1,
2022,4,Emilia Romagna Grand Prix,Haas F1 Team,Kevin Magnussen,Mick Schumacher,29,121,9,17,2.0,0.0,1,1,1
2022,4,Emilia Romagna Grand Prix,Haas F1 Team,Mick Schumacher,Kevin Magnussen,23,24,17,9,0.0,2.0,0,0,0
2022,4,Emilia Romagna Grand Prix,McLaren,Daniel Ricciardo,Lando Norris,32,213,18,3,0.0,15.0,0,0,0
2022,4,Emilia Romagna Grand Prix,McLaren,Lando Norris,Daniel Ricciardo,22,62,3,18,15.0,0.0,1,1,1
2022,4,Emilia Romagna Grand Prix,Mercedes,George Russell,Lewis Hamilton,24,63,4,13,12.0,0.0,1,1,1
2022,4,Emilia Romagna Grand Prix,Mercedes,Lewis Hamilton,George Russell,37,291,13,4,0.0,12.0,0,0,0
2022,4,Emilia Romagna Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,24,144,1,2,26.0,18.0,1,1,1
2022,4,Emilia Romagna Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,32,216,2,1,18.0,26.0,0,0,1
2022,4,Emilia Romagna Grand Prix,Williams,Alexander Albon,Nicholas Latifi,26,41,11,16,0.0,0.0,1,,1
2022,4,Emilia Romagna Grand Prix,Williams,Nicholas Latifi,Alexander Albon,26,42,16,11,0.0,0.0,0,,0
2022,5,Miami Grand Prix,Alfa Romeo,Guanyu Zhou,Valtteri Bottas,22,4,,,,,,0,
2022,5,Miami Grand Prix,Alfa Romeo,Valtteri Bottas,Guanyu Zhou,32,182,,,,,,1,
2022,5,Miami Grand Prix,AlphaTauri,Pierre Gasly,Yuki Tsunoda,26,90,,,,,,1,
2022,5,Miami Grand Prix,AlphaTauri,Yuki Tsunoda,Pierre Gasly,21,25,,,,,,0,
2022,5,Miami Grand Prix,Alpine F1 Team,Esteban Ocon,Fernando Alonso,25,93,8,11,4.0,0.0,1,,1
2022,5,Miami Grand Prix,Alpine F1 Team,Fernando Alonso,Esteban Ocon,40,338,11,8,0.0,4.0,0,,0
2022,5,Miami Grand Prix,Aston Martin,Lance Stroll,Sebastian Vettel,23,104,,,,,,1,
2022,5,Miami Grand Prix,Aston Martin,Sebastian Vettel,Lance Stroll,34,281,,,,,,0,
2022,5,Miami Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,27,144,3,2,15.0,18.0,0,0,1
2022,5,Miami Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,24,84,2,3,18.0,15.0,1,1,1
2022,5,Miami Grand Prix,Haas F1 Team,Kevin Magnussen,Mick Schumacher,29,122,,,,,,0,
2022,5,Miami Grand Prix,Haas F1 Team,Mick Schumacher,Kevin Magnussen,23,25,,,,,,1,
2022,5,Miami Grand Prix,McLaren,Daniel Ricciardo,Lando Norris,32,214,,,,,,0,
2022,5,Miami Grand Prix,McLaren,Lando Norris,Daniel Ricciardo,22,63,,,,,,1,
2022,5,Miami Grand Prix,Mercedes,George Russell,Lewis Hamilton,24,64,5,6,10.0,8.0,1,0,1
2022,5,Miami Grand Prix,Mercedes,Lewis Hamilton,George Russell,37,292,6,5,8.0,10.0,0,1,1
2022,5,Miami Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,24,145,1,4,26.0,12.0,1,1,1
2022,5,Miami Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,32,217,4,1,12.0,26.0,0,0,0
2022,5,Miami Grand Prix,Williams,Alexander Albon,Nicholas Latifi,26,42,9,14,2.0,0.0,1,1,1
2022,5,Miami Grand Prix,Williams,Nicholas Latifi,Alexander Albon,26,43,14,9,0.0,2.0,0,0,0
2022,6,Spanish Grand Prix,Alfa Romeo,Guanyu Zhou,Valtteri Bottas,22,5,,,,,,0,
2022,6,Spanish Grand Prix,Alfa Romeo,Valtteri Bottas,Guanyu Zhou,32,183,,,,,,1,
2022,6,Spanish Grand Prix,AlphaTauri,Pierre Gasly,Yuki Tsunoda,26,91,13,10,0.0,1.0,0,0,0
2022,6,Spanish Grand Prix,AlphaTauri,Yuki Tsunoda,Pierre Gasly,22,26,10,13,1.0,0.0,1,1,1
2022,6,Spanish Grand Prix,Alpine F1 Team,Esteban Ocon,Fernando Alonso,25,94,7,9,6.0,2.0,1,1,1
2022,6,Spanish Grand Prix,Alpine F1 Team,Fernando Alonso,Esteban Ocon,40,339,9,7,2.0,6.0,0,0,0
2022,6,Spanish Grand Prix,Aston Martin,Lance Stroll,Sebastian Vettel,23,105,15,11,0.0,0.0,0,0,0
2022,6,Spanish Grand Prix,Aston Martin,Sebastian Vettel,Lance Stroll,34,282,11,15,0.0,0.0,1,1,1
2022,6,Spanish Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,27,145,,,,,,0,
2022,6,Spanish Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,24,85,,,,,,1,
2022,6,Spanish Grand Prix,Haas F1 Team,Kevin Magnussen,Mick Schumacher,29,123,17,14,0.0,0.0,0,1,0
2022,6,Spanish Grand Prix,Haas F1 Team,Mick Schumacher,Kevin Magnussen,23,26,14,17,0.0,0.0,1,0,1
2022,6,Spanish Grand Prix,McLaren,Daniel Ricciardo,Lando Norris,32,215,12,8,0.0,4.0,0,1,0
2022,6,Spanish Grand Prix,McLaren,Lando Norris,Daniel Ricciardo,22,64,8,12,4.0,0.0,1,0,1
2022,6,Spanish Grand Prix,Mercedes,George Russell,Lewis Hamilton,24,65,3,5,15.0,10.0,1,1,1
2022,6,Spanish Grand Prix,Mercedes,Lewis Hamilton,George Russell,37,293,5,3,10.0,15.0,0,0,0
2022,6,Spanish Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,24,146,1,2,25.0,19.0,1,1,1
2022,6,Spanish Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,32,218,2,1,19.0,25.0,0,0,1
2022,6,Spanish Grand Prix,Williams,Alexander Albon,Nicholas Latifi,26,43,18,16,0.0,0.0,0,1,0
2022,6,Spanish Grand Prix,Williams,Nicholas Latifi,Alexander Albon,26,44,16,18,0.0,0.0,1,0,1
2022,7,Monaco Grand Prix,Alfa Romeo,Guanyu Zhou,Valtteri Bottas,22,6,16,9,0.0,2.0,0,0,0
2022,7,Monaco Grand Prix,Alfa Romeo,Valtteri Bottas,Guanyu Zhou,32,184,9,16,2.0,0.0,1,1,1
2022,7,Monaco Grand Prix,AlphaTauri,Pierre Gasly,Yuki Tsunoda,26,92,11,17,0.0,0.0,1,0,1
2022,7,Monaco Grand Prix,AlphaTauri,Yuki Tsunoda,Pierre Gasly,22,27,17,11,0.0,0.0,0,1,0
2022,7,Monaco Grand Prix,Alpine F1 Team,Esteban Ocon,Fernando Alonso,25,95,12,7,0.0,6.0,0,0,0
2022,7,Monaco Grand Prix,Alpine F1 Team,Fernando Alonso,Esteban Ocon,40,340,7,12,6.0,0.0,1,1,1
2022,7,Monaco Grand Prix,Aston Martin,Lance Stroll,Sebastian Vettel,23,106,14,10,0.0,1.0,0,0,0
2022,7,Monaco Grand Prix,Aston Martin,Sebastian Vettel,Lance Stroll,34,283,10,14,1.0,0.0,1,1,1
2022,7,Monaco Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,27,146,2,4,18.0,12.0,1,0,1
2022,7,Monaco Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,24,86,4,2,12.0,18.0,0,1,0
2022,7,Monaco Grand Prix,Haas F1 Team,Kevin Magnussen,Mick Schumacher,29,124,,,,,,1,
2022,7,Monaco Grand Prix,Haas F1 Team,Mick Schumacher,Kevin Magnussen,23,27,,,,,,0,
2022,7,Monaco Grand Prix,McLaren,Daniel Ricciardo,Lando Norris,32,216,13,6,0.0,9.0,0,0,0
2022,7,Monaco Grand Prix,McLaren,Lando Norris,Daniel Ricciardo,22,65,6,13,9.0,0.0,1,1,1
2022,7,Monaco Grand Prix,Mercedes,George Russell,Lewis Hamilton,24,66,5,8,10.0,4.0,1,1,1
2022,7,Monaco Grand Prix,Mercedes,Lewis Hamilton,George Russell,37,294,8,5,4.0,10.0,0,0,0
2022,7,Monaco Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,24,147,3,1,15.0,25.0,0,0,0
2022,7,Monaco Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,32,219,1,3,25.0,15.0,1,1,1
2022,7,Monaco Grand Prix,Williams,Alexander Albon,Nicholas Latifi,26,44,,,,,,1,
2022,7,Monaco Grand Prix,Williams,Nicholas Latifi,Alexander Albon,26,45,,,,,,0,
2022,8,Azerbaijan Grand Prix,Alfa Romeo,Guanyu Zhou,Valtteri Bottas,23,7,,,,,,1,
2022,8,Azerbaijan Grand Prix,Alfa Romeo,Valtteri Bottas,Guanyu Zhou,32,185,,,,,,0,
2022,8,Azerbaijan Grand Prix,AlphaTauri,Pierre Gasly,Yuki Tsunoda,26,93,5,13,10.0,0.0,1,1,1
2022,8,Azerbaijan Grand Prix,AlphaTauri,Yuki Tsunoda,Pierre Gasly,22,28,13,5,0.0,10.0,0,0,0
2022,8,Azerbaijan Grand Prix,Alpine F1 Team,Esteban Ocon,Fernando Alonso,25,96,10,7,1.0,6.0,0,0,0
2022,8,Azerbaijan Grand Prix,Alpine F1 Team,Fernando Alonso,Esteban Ocon,40,341,7,10,6.0,1.0,1,1,1
2022,8,Azerbaijan Grand Prix,Aston Martin,Lance Stroll,Sebastian Vettel,23,107,,,,,,0,
2022,8,Azerbaijan Grand Prix,Aston Martin,Sebastian Vettel,Lance Stroll,34,284,,,,,,1,
2022,8,Azerbaijan Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,27,147,,,,,,0,
2022,8,Azerbaijan Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,24,87,,,,,,1,
2022,8,Azerbaijan Grand Prix,Haas F1 Team,Kevin Magnussen,Mick Schumacher,29,125,,,,,,1,
2022,8,Azerbaijan Grand Prix,Haas F1 Team,Mick Schumacher,Kevin Magnussen,23,28,,,,,,0,
2022,8,Azerbaijan Grand Prix,McLaren,Daniel Ricciardo,Lando Norris,32,217,8,9,4.0,2.0,1,0,1
2022,8,Azerbaijan Grand Prix,McLaren,Lando Norris,Daniel Ricciardo,22,66,9,8,2.0,4.0,0,1,1
2022,8,Azerbaijan Grand Prix,Mercedes,George Russell,Lewis Hamilton,24,67,3,4,15.0,12.0,1,1,1
2022,8,Azerbaijan Grand Prix,Mercedes,Lewis Hamilton,George Russell,37,295,4,3,12.0,15.0,0,0,1
2022,8,Azerbaijan Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,24,148,1,2,25.0,19.0,1,0,1
2022,8,Azerbaijan Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,32,220,2,1,19.0,25.0,0,1,1
2022,8,Azerbaijan Grand Prix,Williams,Alexander Albon,Nicholas Latifi,26,45,12,15,0.0,0.0,1,1,1
2022,8,Azerbaijan Grand Prix,Williams,Nicholas Latifi,Alexander Albon,26,46,15,12,0.0,0.0,0,0,0
2022,9,Canadian Grand Prix,Alfa Romeo,Guanyu Zhou,Valtteri Bottas,23,8,8,7,4.0,6.0,0,1,1
2022,9,Canadian Grand Prix,Alfa Romeo,Valtteri Bottas,Guanyu Zhou,32,186,7,8,6.0,4.0,1,0,1
2022,9,Canadian Grand Prix,AlphaTauri,Pierre Gasly,Yuki Tsunoda,26,94,,,,,,1,
2022,9,Canadian Grand Prix,AlphaTauri,Yuki Tsunoda,Pierre Gasly,22,29,,,,,,0,
2022,9,Canadian Grand Prix,Alpine F1 Team,Esteban Ocon,Fernando Alonso,25,97,6,9,8.0,2.0,1,0,1
2022,9,Canadian Grand Prix,Alpine F1 Team,Fernando Alonso,Esteban Ocon,40,342,9,6,2.0,8.0,0,1,0
2022,9,Canadian Grand Prix,Aston Martin,Lance Stroll,Sebastian Vettel,23,108,10,12,1.0,0.0,1,0,1
2022,9,Canadian Grand Prix,Aston Martin,Sebastian Vettel,Lance Stroll,34,285,12,10,0.0,1.0,0,1,0
2022,9,Canadian Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,27,148,2,5,19.0,10.0,1,1,1
2022,9,Canadian Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,24,88,5,2,10.0,19.0,0,0,0
2022,9,Canadian Grand Prix,Haas F1 Team,Kevin Magnussen,Mick Schumacher,29,126,,,,,,1,
2022,9,Canadian Grand Prix,Haas F1 Team,Mick Schumacher,Kevin Magnussen,23,29,,,,,,0,
2022,9,Canadian Grand Prix,McLaren,Daniel Ricciardo,Lando Norris,32,218,11,15,0.0,0.0,1,1,1
2022,9,Canadian Grand Prix,McLaren,Lando Norris,Daniel Ricciardo,22,67,15,11,0.0,0.0,0,0,0
2022,9,Canadian Grand Prix,Mercedes,George Russell,Lewis Hamilton,24,68,4,3,12.0,15.0,0,0,1
2022,9,Canadian Grand Prix,Mercedes,Lewis Hamilton,George Russell,37,296,3,4,15.0,12.0,1,1,1
2022,9,Canadian Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,24,149,,,,,,1,
2022,9,Canadian Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,32,221,,,,,,0,
2022,9,Canadian Grand Prix,Williams,Alexander Albon,Nicholas Latifi,26,46,13,16,0.0,0.0,1,1,1
2022,9,Canadian Grand Prix,Williams,Nicholas Latifi,Alexander Albon,26,47,16,13,0.0,0.0,0,0,0
2022,10,British Grand Prix,Alfa Romeo,Guanyu Zhou,Valtteri Bottas,23,9,,,,,,1,
2022,10,British Grand Prix,Alfa Romeo,Valtteri Bottas,Guanyu Zhou,32,187,,,,,,0,
2022,10,British Grand Prix,AlphaTauri,Pierre Gasly,Yuki Tsunoda,26,95,,,,,,1,
2022,10,British Grand Prix,AlphaTauri,Yuki Tsunoda,Pierre Gasly,22,30,,,,,,0,
2022,10,British Grand Prix,Alpine F1 Team,Esteban Ocon,Fernando Alonso,25,98,,,,,,0,
2022,10,British Grand Prix,Alpine F1 Team,Fernando Alonso,Esteban Ocon,40,343,,,,,,1,
2022,10,British Grand Prix,Aston Martin,Lance Stroll,Sebastian Vettel,23,109,11,9,0.0,2.0,0,0,0
2022,10,British Grand Prix,Aston Martin,Sebastian Vettel,Lance Stroll,35,286,9,11,2.0,0.0,1,1,1
2022,10,British Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,27,149,1,4,25.0,12.0,1,1,1
2022,10,British Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,24,89,4,1,12.0,25.0,0,0,0
2022,10,British Grand Prix,Haas F1 Team,Kevin Magnussen,Mick Schumacher,29,127,10,8,1.0,4.0,0,1,0
2022,10,British Grand Prix,Haas F1 Team,Mick Schumacher,Kevin Magnussen,23,30,8,10,4.0,1.0,1,0,1
2022,10,British Grand Prix,McLaren,Daniel Ricciardo,Lando Norris,33,219,13,6,0.0,8.0,0,0,0
2022,10,British Grand Prix,McLaren,Lando Norris,Daniel Ricciardo,22,68,6,13,8.0,0.0,1,1,1
2022,10,British Grand Prix,Mercedes,George Russell,Lewis Hamilton,24,69,,,,,,0,
2022,10,British Grand Prix,Mercedes,Lewis Hamilton,George Russell,37,297,,,,,,1,
2022,10,British Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,24,150,7,2,6.0,18.0,0,1,0
2022,10,British Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,32,222,2,7,18.0,6.0,1,0,1
2022,10,British Grand Prix,Williams,Alexander Albon,Nicholas Latifi,26,47,,,,,,0,
2022,10,British Grand Prix,Williams,Nicholas Latifi,Alexander Albon,27,48,,,,,,1,
2022,11,Austrian Grand Prix,Alfa Romeo,Guanyu Zhou,Valtteri Bottas,23,10,14,11,0.0,0.0,0,0,0
2022,11,Austrian Grand Prix,Alfa Romeo,Valtteri Bottas,Guanyu Zhou,32,188,11,14,0.0,0.0,1,1,1
2022,11,Austrian Grand Prix,AlphaTauri,Pierre Gasly,Yuki Tsunoda,26,96,15,16,0.0,0.0,1,1,1
2022,11,Austrian Grand Prix,AlphaTauri,Yuki Tsunoda,Pierre Gasly,22,31,16,15,0.0,0.0,0,0,1
2022,11,Austrian Grand Prix,Alpine F1 Team,Esteban Ocon,Fernando Alonso,25,99,5,10,10.0,1.0,1,1,1
2022,11,Austrian Grand Prix,Alpine F1 Team,Fernando Alonso,Esteban Ocon,40,344,10,5,1.0,10.0,0,0,0
2022,11,Austrian Grand Prix,Aston Martin,Lance Stroll,Sebastian Vettel,23,110,13,17,0.0,0.0,1,1,1
2022,11,Austrian Grand Prix,Aston Martin,Sebastian Vettel,Lance Stroll,35,287,17,13,0.0,0.0,0,0,0
2022,11,Austrian Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,27,150,,,,,,0,
2022,11,Austrian Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,24,90,,,,,,1,
2022,11,Austrian Grand Prix,Haas F1 Team,Kevin Magnussen,Mick Schumacher,29,128,8,6,4.0,8.0,0,1,0
2022,11,Austrian Grand Prix,Haas F1 Team,Mick Schumacher,Kevin Magnussen,23,31,6,8,8.0,4.0,1,0,1
2022,11,Austrian Grand Prix,McLaren,Daniel Ricciardo,Lando Norris,33,220,9,7,2.0,6.0,0,0,0
2022,11,Austrian Grand Prix,McLaren,Lando Norris,Daniel Ricciardo,22,69,7,9,6.0,2.0,1,1,1
2022,11,Austrian Grand Prix,Mercedes,George Russell,Lewis Hamilton,24,70,4,3,12.0,15.0,0,1,1
2022,11,Austrian Grand Prix,Mercedes,Lewis Hamilton,George Russell,37,298,3,4,15.0,12.0,1,0,1
2022,11,Austrian Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,24,151,,,,,,1,
2022,11,Austrian Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,32,223,,,,,,0,
2022,11,Austrian Grand Prix,Williams,Alexander Albon,Nicholas Latifi,26,48,,,,,,1,
2022,11,Austrian Grand Prix,Williams,Nicholas Latifi,Alexander Albon,27,49,,,,,,0,
2022,12,French Grand Prix,Alfa Romeo,Guanyu Zhou,Valtteri Bottas,23,11,16,14,0.0,0.0,0,0,0
2022,12,French Grand Prix,Alfa Romeo,Valtteri Bottas,Guanyu Zhou,32,189,14,16,0.0,0.0,1,1,1
2022,12,French Grand Prix,AlphaTauri,Pierre Gasly,Yuki Tsunoda,26,97,,,,,,0,
2022,12,French Grand Prix,AlphaTauri,Yuki Tsunoda,Pierre Gasly,22,32,,,,,,1,
2022,12,French Grand Prix,Alpine F1 Team,Esteban Ocon,Fernando Alonso,25,100,8,6,4.0,8.0,0,0,0
2022,12,French Grand Prix,Alpine F1 Team,Fernando Alonso,Esteban Ocon,40,345,6,8,8.0,4.0,1,1,1
2022,12,French Grand Prix,Aston Martin,Lance Stroll,Sebastian Vettel,23,111,10,11,1.0,0.0,1,0,1
2022,12,French Grand Prix,Aston Martin,Sebastian Vettel,Lance Stroll,35,288,11,10,0.0,1.0,0,1,1
2022,12,French Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,27,151,,,,,,0,
2022,12,French Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,24,91,,,,,,1,
2022,12,French Grand Prix,Haas F1 Team,Kevin Magnussen,Mick Schumacher,29,129,,,,,,1,
2022,12,French Grand Prix,Haas F1 Team,Mick Schumacher,Kevin Magnussen,23,32,,,,,,0,
2022,12,French Grand Prix,McLaren,Daniel Ricciardo,Lando Norris,33,221,9,7,2.0,6.0,0,0,0
2022,12,French Grand Prix,McLaren,Lando Norris,Daniel Ricciardo,22,70,7,9,6.0,2.0,1,1,1
2022,12,French Grand Prix,Mercedes,George Russell,Lewis Hamilton,24,71,3,2,15.0,18.0,0,0,1
2022,12,French Grand Prix,Mercedes,Lewis Hamilton,George Russell,37,299,2,3,18.0,15.0,1,1,1
2022,12,French Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,24,152,1,4,25.0,12.0,1,1,1
2022,12,French Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,32,224,4,1,12.0,25.0,0,0,0
2022,12,French Grand Prix,Williams,Alexander Albon,Nicholas Latifi,26,49,,,,,,1,
2022,12,French Grand Prix,Williams,Nicholas Latifi,Alexander Albon,27,50,,,,,,0,
2022,13,Hungarian Grand Prix,Alfa Romeo,Guanyu Zhou,Valtteri Bottas,23,12,,,,,,0,
2022,13,Hungarian Grand Prix,Alfa Romeo,Valtteri Bottas,Guanyu Zhou,32,190,,,,,,1,
2022,13,Hungarian Grand Prix,AlphaTauri,Pierre Gasly,Yuki Tsunoda,26,98,12,19,0.0,0.0,1,0,1
2022,13,Hungarian Grand Prix,AlphaTauri,Yuki Tsunoda,Pierre Gasly,22,33,19,12,0.0,0.0,0,1,0
2022,13,Hungarian Grand Prix,Alpine F1 Team,Esteban Ocon,Fernando Alonso,25,101,9,8,2.0,4.0,0,1,1
2022,13,Hungarian Grand Prix,Alpine F1 Team,Fernando Alonso,Esteban Ocon,41,346,8,9,4.0,2.0,1,0,1
2022,13,Hungarian Grand Prix,Aston Martin,Lance Stroll,Sebastian Vettel,23,112,11,10,0.0,1.0,0,1,1
2022,13,Hungarian Grand Prix,Aston Martin,Sebastian Vettel,Lance Stroll,35,289,10,11,1.0,0.0,1,0,1
2022,13,Hungarian Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,27,152,4,6,12.0,8.0,1,1,1
2022,13,Hungarian Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,24,92,6,4,8.0,12.0,0,0,0
2022,13,Hungarian Grand Prix,Haas F1 Team,Kevin Magnussen,Mick Schumacher,29,130,16,14,0.0,0.0,0,1,0
2022,13,Hungarian Grand Prix,Haas F1 Team,Mick Schumacher,Kevin Magnussen,23,33,14,16,0.0,0.0,1,0,1
2022,13,Hungarian Grand Prix,McLaren,Daniel Ricciardo,Lando Norris,33,222,15,7,0.0,6.0,0,0,0
2022,13,Hungarian Grand Prix,McLaren,Lando Norris,Daniel Ricciardo,22,71,7,15,6.0,0.0,1,1,1
2022,13,Hungarian Grand Prix,Mercedes,George Russell,Lewis Hamilton,24,72,3,2,15.0,19.0,0,1,1
2022,13,Hungarian Grand Prix,Mercedes,Lewis Hamilton,George Russell,37,300,2,3,19.0,15.0,1,0,1
2022,13,Hungarian Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,24,153,1,5,25.0,10.0,1,1,1
2022,13,Hungarian Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,32,225,5,1,10.0,25.0,0,0,0
2022,13,Hungarian Grand Prix,Williams,Alexander Albon,Nicholas Latifi,26,50,17,18,0.0,0.0,1,1,1
2022,13,Hungarian Grand Prix,Williams,Nicholas Latifi,Alexander Albon,27,51,18,17,0.0,0.0,0,0,1
2022,14,Belgian Grand Prix,Alfa Romeo,Guanyu Zhou,Valtteri Bottas,23,13,,,,,,1,
2022,14,Belgian Grand Prix,Alfa Romeo,Valtteri Bottas,Guanyu Zhou,33,191,,,,,,0,
2022,14,Belgian Grand Prix,AlphaTauri,Pierre Gasly,Yuki Tsunoda,26,99,9,13,2.0,0.0,1,1,1
2022,14,Belgian Grand Prix,AlphaTauri,Yuki Tsunoda,Pierre Gasly,22,34,13,9,0.0,2.0,0,0,0
2022,14,Belgian Grand Prix,Alpine F1 Team,Esteban Ocon,Fernando Alonso,25,102,7,5,6.0,10.0,0,1,0
2022,14,Belgian Grand Prix,Alpine F1 Team,Fernando Alonso,Esteban Ocon,41,347,5,7,10.0,6.0,1,0,1
2022,14,Belgian Grand Prix,Aston Martin,Lance Stroll,Sebastian Vettel,23,113,11,8,0.0,4.0,0,1,0
2022,14,Belgian Grand Prix,Aston Martin,Sebastian Vettel,Lance Stroll,35,290,8,11,4.0,0.0,1,0,1
2022,14,Belgian Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,27,153,3,6,15.0,8.0,1,1,1
2022,14,Belgian Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,24,93,6,3,8.0,15.0,0,0,0
2022,14,Belgian Grand Prix,Haas F1 Team,Kevin Magnussen,Mick Schumacher,29,131,16,17,0.0,0.0,1,0,1
2022,14,Belgian Grand Prix,Haas F1 Team,Mick Schumacher,Kevin Magnussen,23,34,17,16,0.0,0.0,0,1,1
2022,14,Belgian Grand Prix,McLaren,Daniel Ricciardo,Lando Norris,33,223,15,12,0.0,0.0,0,0,0
2022,14,Belgian Grand Prix,McLaren,Lando Norris,Daniel Ricciardo,22,72,12,15,0.0,0.0,1,1,1
2022,14,Belgian Grand Prix,Mercedes,George Russell,Lewis Hamilton,24,73,,,,,,0,
2022,14,Belgian Grand Prix,Mercedes,Lewis Hamilton,George Russell,37,301,,,,,,1,
2022,14,Belgian Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,24,154,1,2,26.0,18.0,1,1,1
2022,14,Belgian Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,32,226,2,1,18.0,26.0,0,0,1
2022,14,Belgian Grand Prix,Williams,Alexander Albon,Nicholas Latifi,26,51,10,18,1.0,0.0,1,1,1
2022,14,Belgian Grand Prix,Williams,Nicholas Latifi,Alexander Albon,27,52,18,10,0.0,1.0,0,0,0
2022,15,Dutch Grand Prix,Alfa Romeo,Guanyu Zhou,Valtteri Bottas,23,14,,,,,,1,
2022,15,Dutch Grand Prix,Alfa Romeo,Valtteri Bottas,Guanyu Zhou,33,192,,,,,,0,
2022,15,Dutch Grand Prix,AlphaTauri,Pierre Gasly,Yuki Tsunoda,26,100,,,,,,0,
2022,15,Dutch Grand Prix,AlphaTauri,Yuki Tsunoda,Pierre Gasly,22,35,,,,,,1,
2022,15,Dutch Grand Prix,Alpine F1 Team,Esteban Ocon,Fernando Alonso,25,103,9,6,2.0,8.0,0,1,0
2022,15,Dutch Grand Prix,Alpine F1 Team,Fernando Alonso,Esteban Ocon,41,348,6,9,8.0,2.0,1,0,1
2022,15,Dutch Grand Prix,Aston Martin,Lance Stroll,Sebastian Vettel,23,114,10,14,1.0,0.0,1,1,1
2022,15,Dutch Grand Prix,Aston Martin,Sebastian Vettel,Lance Stroll,35,291,14,10,0.0,1.0,0,0,0
2022,15,Dutch Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,28,154,8,3,4.0,15.0,0,0,0
2022,15,Dutch Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,24,94,3,8,15.0,4.0,1,1,1
2022,15,Dutch Grand Prix,Haas F1 Team,Kevin Magnussen,Mick Schumacher,29,132,15,13,0.0,0.0,0,0,0
2022,15,Dutch Grand Prix,Haas F1 Team,Mick Schumacher,Kevin Magnussen,23,35,13,15,0.0,0.0,1,1,1
2022,15,Dutch Grand Prix,McLaren,Daniel Ricciardo,Lando Norris,33,224,17,7,0.0,6.0,0,0,0
2022,15,Dutch Grand Prix,McLaren,Lando Norris,Daniel Ricciardo,22,73,7,17,6.0,0.0,1,1,1
2022,15,Dutch Grand Prix,Mercedes,George Russell,Lewis Hamilton,24,74,2,4,18.0,12.0,1,0,1
2022,15,Dutch Grand Prix,Mercedes,Lewis Hamilton,George Russell,37,302,4,2,12.0,18.0,0,1,0
2022,15,Dutch Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,24,155,1,5,26.0,10.0,1,1,1
2022,15,Dutch Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,32,227,5,1,10.0,26.0,0,0,0
2022,15,Dutch Grand Prix,Williams,Alexander Albon,Nicholas Latifi,26,52,12,18,0.0,0.0,1,1,1
2022,15,Dutch Grand Prix,Williams,Nicholas Latifi,Alexander Albon,27,53,18,12,0.0,0.0,0,0,0
2022,16,Italian Grand Prix,Alfa Romeo,Guanyu Zhou,Valtteri Bottas,23,15,10,13,1.0,0.0,1,0,1
2022,16,Italian Grand Prix,Alfa Romeo,Valtteri Bottas,Guanyu Zhou,33,193,13,10,0.0,1.0,0,1,0
2022,16,Italian Grand Prix,AlphaTauri,Pierre Gasly,Yuki Tsunoda,26,101,8,14,4.0,0.0,1,1,1
2022,16,Italian Grand Prix,AlphaTauri,Yuki Tsunoda,Pierre Gasly,22,36,14,8,0.0,4.0,0,0,0
2022,16,Italian Grand Prix,Alpine F1 Team,Esteban Ocon,Fernando Alonso,25,104,,,,,,0,
2022,16,Italian Grand Prix,Alpine F1 Team,Fernando Alonso,Esteban Ocon,41,349,,,,,,1,
2022,16,Italian Grand Prix,Aston Martin,Lance Stroll,Sebastian Vettel,23,115,,,,,,0,
2022,16,Italian Grand Prix,Aston Martin,Sebastian Vettel,Lance Stroll,35,292,,,,,,1,
2022,16,Italian Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,28,155,4,2,12.0,18.0,0,0,0
2022,16,Italian Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,24,95,2,4,18.0,12.0,1,1,1
2022,16,Italian Grand Prix,Haas F1 Team,Kevin Magnussen,Mick Schumacher,29,133,16,12,0.0,0.0,0,1,0
2022,16,Italian Grand Prix,Haas F1 Team,Mick Schumacher,Kevin Magnussen,23,36,12,16,0.0,0.0,1,0,1
2022,16,Italian Grand Prix,McLaren,Daniel Ricciardo,Lando Norris,33,225,,,,,,0,
2022,16,Italian Grand Prix,McLaren,Lando Norris,Daniel Ricciardo,22,74,,,,,,1,
2022,16,Italian Grand Prix,Mercedes,George Russell,Lewis Hamilton,24,75,3,5,15.0,10.0,1,0,1
2022,16,Italian Grand Prix,Mercedes,Lewis Hamilton,George Russell,37,303,5,3,10.0,15.0,0,1,0
2022,16,Italian Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,24,156,1,6,25.0,9.0,1,1,1
2022,16,Italian Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,32,228,6,1,9.0,25.0,0,0,0
2022,16,Italian Grand Prix,Williams,Nicholas Latifi,Nyck de Vries,27,54,15,9,0.0,2.0,0,0,0
2022,16,Italian Grand Prix,Williams,Nyck de Vries,Nicholas Latifi,27,0,9,15,2.0,0.0,1,1,1
2022,17,Singapore Grand Prix,Alfa Romeo,Guanyu Zhou,Valtteri Bottas,23,16,,,,,,1,
2022,17,Singapore Grand Prix,Alfa Romeo,Valtteri Bottas,Guanyu Zhou,33,194,,,,,,0,
2022,17,Singapore Grand Prix,AlphaTauri,Pierre Gasly,Yuki Tsunoda,26,102,,,,,,1,
2022,17,Singapore Grand Prix,AlphaTauri,Yuki Tsunoda,Pierre Gasly,22,37,,,,,,0,
2022,17,Singapore Grand Prix,Alpine F1 Team,Esteban Ocon,Fernando Alonso,26,105,,,,,,0,
2022,17,Singapore Grand Prix,Alpine F1 Team,Fernando Alonso,Esteban Ocon,41,350,,,,,,1,
2022,17,Singapore Grand Prix,Aston Martin,Lance Stroll,Sebastian Vettel,23,116,6,8,8.0,4.0,1,1,1
2022,17,Singapore Grand Prix,Aston Martin,Sebastian Vettel,Lance Stroll,35,293,8,6,4.0,8.0,0,0,0
2022,17,Singapore Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,28,156,3,2,15.0,18.0,0,0,1
2022,17,Singapore Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,24,96,2,3,18.0,15.0,1,1,1
2022,17,Singapore Grand Prix,Haas F1 Team,Kevin Magnussen,Mick Schumacher,29,134,12,13,0.0,0.0,1,1,1
2022,17,Singapore Grand Prix,Haas F1 Team,Mick Schumacher,Kevin Magnussen,23,37,13,12,0.0,0.0,0,0,1
2022,17,Singapore Grand Prix,McLaren,Daniel Ricciardo,Lando Norris,33,226,5,4,10.0,12.0,0,0,1
2022,17,Singapore Grand Prix,McLaren,Lando Norris,Daniel Ricciardo,22,75,4,5,12.0,10.0,1,1,1
2022,17,Singapore Grand Prix,Mercedes,George Russell,Lewis Hamilton,24,76,14,9,0.0,2.0,0,0,0
2022,17,Singapore Grand Prix,Mercedes,Lewis Hamilton,George Russell,37,304,9,14,2.0,0.0,1,1,1
2022,17,Singapore Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,25,157,7,1,6.0,25.0,0,0,0
2022,17,Singapore Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,32,229,1,7,25.0,6.0,1,1,1
2022,17,Singapore Grand Prix,Williams,Alexander Albon,Nicholas Latifi,26,53,,,,,,1,
2022,17,Singapore Grand Prix,Williams,Nicholas Latifi,Alexander Albon,27,55,,,,,,0,
2022,18,Japanese Grand Prix,Alfa Romeo,Guanyu Zhou,Valtteri Bottas,23,17,16,15,0.0,0.0,0,0,1
2022,18,Japanese Grand Prix,Alfa Romeo,Valtteri Bottas,Guanyu Zhou,33,195,15,16,0.0,0.0,1,1,1
2022,18,Japanese Grand Prix,AlphaTauri,Pierre Gasly,Yuki Tsunoda,26,103,18,13,0.0,0.0,0,0,0
2022,18,Japanese Grand Prix,AlphaTauri,Yuki Tsunoda,Pierre Gasly,22,38,13,18,0.0,0.0,1,1,1
2022,18,Japanese Grand Prix,Alpine F1 Team,Esteban Ocon,Fernando Alonso,26,106,4,7,12.0,6.0,1,1,1
2022,18,Japanese Grand Prix,Alpine F1 Team,Fernando Alonso,Esteban Ocon,41,351,7,4,6.0,12.0,0,0,0
2022,18,Japanese Grand Prix,Aston Martin,Lance Stroll,Sebastian Vettel,23,117,12,6,0.0,8.0,0,0,0
2022,18,Japanese Grand Prix,Aston Martin,Sebastian Vettel,Lance Stroll,35,294,6,12,8.0,0.0,1,1,1
2022,18,Japanese Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,28,157,,,,,,0,
2022,18,Japanese Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,24,97,,,,,,1,
2022,18,Japanese Grand Prix,Haas F1 Team,Kevin Magnussen,Mick Schumacher,30,135,14,17,0.0,0.0,1,0,1
2022,18,Japanese Grand Prix,Haas F1 Team,Mick Schumacher,Kevin Magnussen,23,38,17,14,0.0,0.0,0,1,0
2022,18,Japanese Grand Prix,McLaren,Daniel Ricciardo,Lando Norris,33,227,11,10,0.0,1.0,0,0,1
2022,18,Japanese Grand Prix,McLaren,Lando Norris,Daniel Ricciardo,22,76,10,11,1.0,0.0,1,1,1
2022,18,Japanese Grand Prix,Mercedes,George Russell,Lewis Hamilton,24,77,8,5,4.0,10.0,0,0,0
2022,18,Japanese Grand Prix,Mercedes,Lewis Hamilton,George Russell,37,305,5,8,10.0,4.0,1,1,1
2022,18,Japanese Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,25,158,1,2,25.0,18.0,1,1,1
2022,18,Japanese Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,32,230,2,1,18.0,25.0,0,0,1
2022,18,Japanese Grand Prix,Williams,Alexander Albon,Nicholas Latifi,26,54,,,,,,1,
2022,18,Japanese Grand Prix,Williams,Nicholas Latifi,Alexander Albon,27,56,,,,,,0,
2022,19,United States Grand Prix,Alfa Romeo,Guanyu Zhou,Valtteri Bottas,23,18,,,,,,0,
2022,19,United States Grand Prix,Alfa Romeo,Valtteri Bottas,Guanyu Zhou,33,196,,,,,,1,
2022,19,United States Grand Prix,AlphaTauri,Pierre Gasly,Yuki Tsunoda,26,104,14,10,0.0,1.0,0,1,0
2022,19,United States Grand Prix,AlphaTauri,Yuki Tsunoda,Pierre Gasly,22,39,10,14,1.0,0.0,1,0,1
2022,19,United States Grand Prix,Alpine F1 Team,Esteban Ocon,Fernando Alonso,26,107,11,7,0.0,6.0,0,0,0
2022,19,United States Grand Prix,Alpine F1 Team,Fernando Alonso,Esteban Ocon,41,352,7,11,6.0,0.0,1,1,1
2022,19,United States Grand Prix,Aston Martin,Lance Stroll,Sebastian Vettel,23,118,,,,,,1,
2022,19,United States Grand Prix,Aston Martin,Sebastian Vettel,Lance Stroll,35,295,,,,,,0,
2022,19,United States Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,28,158,,,,,,1,
2022,19,United States Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,25,98,,,,,,0,
2022,19,United States Grand Prix,Haas F1 Team,Kevin Magnussen,Mick Schumacher,30,136,9,15,2.0,0.0,1,1,1
2022,19,United States Grand Prix,Haas F1 Team,Mick Schumacher,Kevin Magnussen,23,39,15,9,0.0,2.0,0,0,0
2022,19,United States Grand Prix,McLaren,Daniel Ricciardo,Lando Norris,33,228,16,6,0.0,8.0,0,0,0
2022,19,United States Grand Prix,McLaren,Lando Norris,Daniel Ricciardo,22,77,6,16,8.0,0.0,1,1,1
2022,19,United States Grand Prix,Mercedes,George Russell,Lewis Hamilton,24,78,5,2,11.0,18.0,0,0,0
2022,19,United States Grand Prix,Mercedes,Lewis Hamilton,George Russell,37,306,2,5,18.0,11.0,1,1,1
2022,19,United States Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,25,159,1,4,25.0,12.0,1,1,1
2022,19,United States Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,32,231,4,1,12.0,25.0,0,0,0
2022,19,United States Grand Prix,Williams,Alexander Albon,Nicholas Latifi,26,55,13,17,0.0,0.0,1,1,1
2022,19,United States Grand Prix,Williams,Nicholas Latifi,Alexander Albon,27,57,17,13,0.0,0.0,0,0,0
2022,20,Mexico City Grand Prix,Alfa Romeo,Guanyu Zhou,Valtteri Bottas,23,19,13,10,0.0,1.0,0,0,0
2022,20,Mexico City Grand Prix,Alfa Romeo,Valtteri Bottas,Guanyu Zhou,33,197,10,13,1.0,0.0,1,1,1
2022,20,Mexico City Grand Prix,AlphaTauri,Pierre Gasly,Yuki Tsunoda,26,105,,,,,,0,
2022,20,Mexico City Grand Prix,AlphaTauri,Yuki Tsunoda,Pierre Gasly,22,40,,,,,,1,
2022,20,Mexico City Grand Prix,Alpine F1 Team,Esteban Ocon,Fernando Alonso,26,108,,,,,,0,
2022,20,Mexico City Grand Prix,Alpine F1 Team,Fernando Alonso,Esteban Ocon,41,353,,,,,,1,
2022,20,Mexico City Grand Prix,Aston Martin,Lance Stroll,Sebastian Vettel,24,119,15,14,0.0,0.0,0,0,1
2022,20,Mexico City Grand Prix,Aston Martin,Sebastian Vettel,Lance Stroll,35,296,14,15,0.0,0.0,1,1,1
2022,20,Mexico City Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,28,159,5,6,10.0,8.0,1,1,1
2022,20,Mexico City Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,25,99,6,5,8.0,10.0,0,0,1
2022,20,Mexico City Grand Prix,Haas F1 Team,Kevin Magnussen,Mick Schumacher,30,137,17,16,0.0,0.0,0,1,1
2022,20,Mexico City Grand Prix,Haas F1 Team,Mick Schumacher,Kevin Magnussen,23,40,16,17,0.0,0.0,1,0,1
2022,20,Mexico City Grand Prix,McLaren,Daniel Ricciardo,Lando Norris,33,229,7,9,6.0,2.0,1,0,1
2022,20,Mexico City Grand Prix,McLaren,Lando Norris,Daniel Ricciardo,22,78,9,7,2.0,6.0,0,1,0
2022,20,Mexico City Grand Prix,Mercedes,George Russell,Lewis Hamilton,24,79,4,2,13.0,18.0,0,1,0
2022,20,Mexico City Grand Prix,Mercedes,Lewis Hamilton,George Russell,37,307,2,4,18.0,13.0,1,0,1
2022,20,Mexico City Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,25,160,1,3,25.0,15.0,1,1,1
2022,20,Mexico City Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,32,232,3,1,15.0,25.0,0,0,0
2022,20,Mexico City Grand Prix,Williams,Alexander Albon,Nicholas Latifi,26,56,12,18,0.0,0.0,1,1,1
2022,20,Mexico City Grand Prix,Williams,Nicholas Latifi,Alexander Albon,27,58,18,12,0.0,0.0,0,0,0
2022,21,São Paulo Grand Prix,Alfa Romeo,Guanyu Zhou,Valtteri Bottas,23,20,12,9,0.0,2.0,0,1,0
2022,21,São Paulo Grand Prix,Alfa Romeo,Valtteri Bottas,Guanyu Zhou,33,198,9,12,2.0,0.0,1,0,1
2022,21,São Paulo Grand Prix,AlphaTauri,Pierre Gasly,Yuki Tsunoda,26,106,14,17,0.0,0.0,1,1,1
2022,21,São Paulo Grand Prix,AlphaTauri,Yuki Tsunoda,Pierre Gasly,22,41,17,14,0.0,0.0,0,0,0
2022,21,São Paulo Grand Prix,Alpine F1 Team,Esteban Ocon,Fernando Alonso,26,109,8,5,4.0,10.0,0,1,0
2022,21,São Paulo Grand Prix,Alpine F1 Team,Fernando Alonso,Esteban Ocon,41,354,5,8,10.0,4.0,1,0,1
2022,21,São Paulo Grand Prix,Aston Martin,Lance Stroll,Sebastian Vettel,24,120,10,11,1.0,0.0,1,0,1
2022,21,São Paulo Grand Prix,Aston Martin,Sebastian Vettel,Lance Stroll,35,297,11,10,0.0,1.0,0,1,1
2022,21,São Paulo Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,28,160,3,4,15.0,12.0,1,1,1
2022,21,São Paulo Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,25,100,4,3,12.0,15.0,0,0,1
2022,21,São Paulo Grand Prix,Haas F1 Team,Kevin Magnussen,Mick Schumacher,30,138,,,,,,1,
2022,21,São Paulo Grand Prix,Haas F1 Team,Mick Schumacher,Kevin Magnussen,23,41,,,,,,0,
2022,21,São Paulo Grand Prix,McLaren,Daniel Ricciardo,Lando Norris,33,230,,,,,,0,
2022,21,São Paulo Grand Prix,McLaren,Lando Norris,Daniel Ricciardo,23,79,,,,,,1,
2022,21,São Paulo Grand Prix,Mercedes,George Russell,Lewis Hamilton,24,80,1,2,26.0,18.0,1,1,1
2022,21,São Paulo Grand Prix,Mercedes,Lewis Hamilton,George Russell,37,308,2,1,18.0,26.0,0,0,1
2022,21,São Paulo Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,25,161,6,7,8.0,6.0,1,1,1
2022,21,São Paulo Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,32,233,7,6,6.0,8.0,0,0,1
2022,21,São Paulo Grand Prix,Williams,Alexander Albon,Nicholas Latifi,26,57,15,16,0.0,0.0,1,1,1
2022,21,São Paulo Grand Prix,Williams,Nicholas Latifi,Alexander Albon,27,59,16,15,0.0,0.0,0,0,1
2022,22,Abu Dhabi Grand Prix,Alfa Romeo,Guanyu Zhou,Valtteri Bottas,23,21,12,15,0.0,0.0,1,1,1
2022,22,Abu Dhabi Grand Prix,Alfa Romeo,Valtteri Bottas,Guanyu Zhou,33,199,15,12,0.0,0.0,0,0,0
2022,22,Abu Dhabi Grand Prix,AlphaTauri,Pierre Gasly,Yuki Tsunoda,26,107,14,11,0.0,0.0,0,0,0
2022,22,Abu Dhabi Grand Prix,AlphaTauri,Yuki Tsunoda,Pierre Gasly,22,42,11,14,0.0,0.0,1,1,1
2022,22,Abu Dhabi Grand Prix,Alpine F1 Team,Esteban Ocon,Fernando Alonso,26,110,,,,,,1,
2022,22,Abu Dhabi Grand Prix,Alpine F1 Team,Fernando Alonso,Esteban Ocon,41,355,,,,,,0,
2022,22,Abu Dhabi Grand Prix,Aston Martin,Lance Stroll,Sebastian Vettel,24,121,8,10,4.0,1.0,1,0,1
2022,22,Abu Dhabi Grand Prix,Aston Martin,Sebastian Vettel,Lance Stroll,35,298,10,8,1.0,4.0,0,1,0
2022,22,Abu Dhabi Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,28,161,4,2,12.0,18.0,0,0,0
2022,22,Abu Dhabi Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,25,101,2,4,18.0,12.0,1,1,1
2022,22,Abu Dhabi Grand Prix,Haas F1 Team,Kevin Magnussen,Mick Schumacher,30,139,17,16,0.0,0.0,0,0,1
2022,22,Abu Dhabi Grand Prix,Haas F1 Team,Mick Schumacher,Kevin Magnussen,23,42,16,17,0.0,0.0,1,1,1
2022,22,Abu Dhabi Grand Prix,McLaren,Daniel Ricciardo,Lando Norris,33,231,9,6,2.0,9.0,0,0,0
2022,22,Abu Dhabi Grand Prix,McLaren,Lando Norris,Daniel Ricciardo,23,80,6,9,9.0,2.0,1,1,1
2022,22,Abu Dhabi Grand Prix,Mercedes,George Russell,Lewis Hamilton,24,81,,,,,,0,
2022,22,Abu Dhabi Grand Prix,Mercedes,Lewis Hamilton,George Russell,37,309,,,,,,1,
2022,22,Abu Dhabi Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,25,162,1,3,25.0,15.0,1,1,1
2022,22,Abu Dhabi Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,32,234,3,1,15.0,25.0,0,0,0
2022,22,Abu Dhabi Grand Prix,Williams,Alexander Albon,Nicholas Latifi,26,58,,,,,,1,
2022,22,Abu Dhabi Grand Prix,Williams,Nicholas Latifi,Alexander Albon,27,60,,,,,,0,
2023,1,Bahrain Grand Prix,Alfa Romeo,Guanyu Zhou,Valtteri Bottas,23,22,16,8,0.0,4.0,0,0,0
2023,1,Bahrain Grand Prix,Alfa Romeo,Valtteri Bottas,Guanyu Zhou,33,200,8,16,4.0,0.0,1,1,1
2023,1,Bahrain Grand Prix,AlphaTauri,Nyck de Vries,Yuki Tsunoda,28,1,14,11,0.0,0.0,0,0,0
2023,1,Bahrain Grand Prix,AlphaTauri,Yuki Tsunoda,Nyck de Vries,22,43,11,14,0.0,0.0,1,1,1
2023,1,Bahrain Grand Prix,Alpine F1 Team,Esteban Ocon,Pierre Gasly,26,111,,,,,,1,
2023,1,Bahrain Grand Prix,Alpine F1 Team,Pierre Gasly,Esteban Ocon,27,108,,,,,,0,
2023,1,Bahrain Grand Prix,Aston Martin,Fernando Alonso,Lance Stroll,41,356,3,6,15.0,8.0,1,1,1
2023,1,Bahrain Grand Prix,Aston Martin,Lance Stroll,Fernando Alonso,24,122,6,3,8.0,15.0,0,0,0
2023,1,Bahrain Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,28,162,,,,,,0,
2023,1,Bahrain Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,25,102,,,,,,1,
2023,1,Bahrain Grand Prix,Haas F1 Team,Kevin Magnussen,Nico Hülkenberg,30,140,13,15,0.0,0.0,1,0,1
2023,1,Bahrain Grand Prix,Haas F1 Team,Nico Hülkenberg,Kevin Magnussen,35,181,15,13,0.0,0.0,0,1,0
2023,1,Bahrain Grand Prix,McLaren,Lando Norris,Oscar Piastri,23,81,,,,,,1,
2023,1,Bahrain Grand Prix,McLaren,Oscar Piastri,Lando Norris,21,0,,,,,,0,
2023,1,Bahrain Grand Prix,Mercedes,George Russell,Lewis Hamilton,25,82,7,5,6.0,10.0,0,1,0
2023,1,Bahrain Grand Prix,Mercedes,Lewis Hamilton,George Russell,38,310,5,7,10.0,6.0,1,0,1
2023,1,Bahrain Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,25,163,1,2,25.0,18.0,1,1,1
2023,1,Bahrain Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,33,235,2,1,18.0,25.0,0,0,1
2023,1,Bahrain Grand Prix,Williams,Alexander Albon,Logan Sargeant,26,59,10,12,1.0,0.0,1,1,1
2023,1,Bahrain Grand Prix,Williams,Logan Sargeant,Alexander Albon,22,0,12,10,0.0,1.0,0,0,0
2023,2,Saudi Arabian Grand Prix,Alfa Romeo,Guanyu Zhou,Valtteri Bottas,23,23,13,18,0.0,0.0,1,1,1
2023,2,Saudi Arabian Grand Prix,Alfa Romeo,Valtteri Bottas,Guanyu Zhou,33,201,18,13,0.0,0.0,0,0,0
2023,2,Saudi Arabian Grand Prix,AlphaTauri,Nyck de Vries,Yuki Tsunoda,28,2,14,11,0.0,0.0,0,0,0
2023,2,Saudi Arabian Grand Prix,AlphaTauri,Yuki Tsunoda,Nyck de Vries,22,44,11,14,0.0,0.0,1,1,1
2023,2,Saudi Arabian Grand Prix,Alpine F1 Team,Esteban Ocon,Pierre Gasly,26,112,8,9,4.0,2.0,1,1,1
2023,2,Saudi Arabian Grand Prix,Alpine F1 Team,Pierre Gasly,Esteban Ocon,27,109,9,8,2.0,4.0,0,0,1
2023,2,Saudi Arabian Grand Prix,Aston Martin,Fernando Alonso,Lance Stroll,41,357,,,,,,1,
2023,2,Saudi Arabian Grand Prix,Aston Martin,Lance Stroll,Fernando Alonso,24,123,,,,,,0,
2023,2,Saudi Arabian Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,28,163,6,7,8.0,6.0,1,0,1
2023,2,Saudi Arabian Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,25,103,7,6,6.0,8.0,0,1,1
2023,2,Saudi Arabian Grand Prix,Haas F1 Team,Kevin Magnussen,Nico Hülkenberg,30,141,10,12,1.0,0.0,1,0,1
2023,2,Saudi Arabian Grand Prix,Haas F1 Team,Nico Hülkenberg,Kevin Magnussen,35,182,12,10,0.0,1.0,0,1,0
2023,2,Saudi Arabian Grand Prix,McLaren,Lando Norris,Oscar Piastri,23,82,17,15,0.0,0.0,0,0,0
2023,2,Saudi Arabian Grand Prix,McLaren,Oscar Piastri,Lando Norris,21,1,15,17,0.0,0.0,1,1,1
2023,2,Saudi Arabian Grand Prix,Mercedes,George Russell,Lewis Hamilton,25,83,4,5,12.0,10.0,1,1,1
2023,2,Saudi Arabian Grand Prix,Mercedes,Lewis Hamilton,George Russell,38,311,5,4,10.0,12.0,0,0,1
2023,2,Saudi Arabian Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,25,164,2,1,19.0,25.0,0,0,1
2023,2,Saudi Arabian Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,33,236,1,2,25.0,19.0,1,1,1
2023,2,Saudi Arabian Grand Prix,Williams,Alexander Albon,Logan Sargeant,26,60,,,,,,1,
2023,2,Saudi Arabian Grand Prix,Williams,Logan Sargeant,Alexander Albon,22,1,,,,,,0,
2023,3,Australian Grand Prix,Alfa Romeo,Guanyu Zhou,Valtteri Bottas,23,24,9,11,2.0,0.0,1,1,1
2023,3,Australian Grand Prix,Alfa Romeo,Valtteri Bottas,Guanyu Zhou,33,202,11,9,0.0,2.0,0,0,0
2023,3,Australian Grand Prix,AlphaTauri,Nyck de Vries,Yuki Tsunoda,28,3,,,,,,0,
2023,3,Australian Grand Prix,AlphaTauri,Yuki Tsunoda,Nyck de Vries,22,45,,,,,,1,
2023,3,Australian Grand Prix,Alpine F1 Team,Esteban Ocon,Pierre Gasly,26,113,,,,,,0,
2023,3,Australian Grand Prix,Alpine F1 Team,Pierre Gasly,Esteban Ocon,27,110,,,,,,1,
2023,3,Australian Grand Prix,Aston Martin,Fernando Alonso,Lance Stroll,41,358,3,4,15.0,12.0,1,1,1
2023,3,Australian Grand Prix,Aston Martin,Lance Stroll,Fernando Alonso,24,124,4,3,12.0,15.0,0,0,1
2023,3,Australian Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,28,164,,,,,,1,
2023,3,Australian Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,25,104,,,,,,0,
2023,3,Australian Grand Prix,Haas F1 Team,Kevin Magnussen,Nico Hülkenberg,30,142,,,,,,0,
2023,3,Australian Grand Prix,Haas F1 Team,Nico Hülkenberg,Kevin Magnussen,35,183,,,,,,1,
2023,3,Australian Grand Prix,McLaren,Lando Norris,Oscar Piastri,23,83,6,8,8.0,4.0,1,1,1
2023,3,Australian Grand Prix,McLaren,Oscar Piastri,Lando Norris,21,2,8,6,4.0,8.0,0,0,0
2023,3,Australian Grand Prix,Mercedes,George Russell,Lewis Hamilton,25,84,,,,,,1,
2023,3,Australian Grand Prix,Mercedes,Lewis Hamilton,George Russell,38,312,,,,,,0,
2023,3,Australian Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,25,165,1,5,25.0,11.0,1,,1
2023,3,Australian Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,33,237,5,1,11.0,25.0,0,,0
2023,3,Australian Grand Prix,Williams,Alexander Albon,Logan Sargeant,27,61,,,,,,1,
2023,3,Australian Grand Prix,Williams,Logan Sargeant,Alexander Albon,22,2,,,,,,0,
2023,4,Azerbaijan Grand Prix,Alfa Romeo,Guanyu Zhou,Valtteri Bottas,23,25,,,,,,0,
2023,4,Azerbaijan Grand Prix,Alfa Romeo,Valtteri Bottas,Guanyu Zhou,33,203,,,,,,1,
2023,4,Azerbaijan Grand Prix,Alpine F1 Team,Esteban Ocon,Pierre Gasly,26,114,15,14,0.0,0.0,0,1,1
2023,4,Azerbaijan Grand Prix,Alpine F1 Team,Pierre Gasly,Esteban Ocon,27,111,14,15,0.0,0.0,1,0,1
2023,4,Azerbaijan Grand Prix,Aston Martin,Fernando Alonso,Lance Stroll,41,359,4,7,12.0,6.0,1,1,1
2023,4,Azerbaijan Grand Prix,Aston Martin,Lance Stroll,Fernando Alonso,24,125,7,4,6.0,12.0,0,0,0
2023,4,Azerbaijan Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,28,165,5,3,10.0,15.0,0,0,0
2023,4,Azerbaijan Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,25,105,3,5,15.0,10.0,1,1,1
2023,4,Azerbaijan Grand Prix,Haas F1 Team,Kevin Magnussen,Nico Hülkenberg,30,143,13,17,0.0,0.0,1,0,1
2023,4,Azerbaijan Grand Prix,Haas F1 Team,Nico Hülkenberg,Kevin Magnussen,35,184,17,13,0.0,0.0,0,1,0
2023,4,Azerbaijan Grand Prix,McLaren,Lando Norris,Oscar Piastri,23,84,9,11,2.0,0.0,1,1,1
2023,4,Azerbaijan Grand Prix,McLaren,Oscar Piastri,Lando Norris,22,3,11,9,0.0,2.0,0,0,0
2023,4,Azerbaijan Grand Prix,Mercedes,George Russell,Lewis Hamilton,25,85,8,6,5.0,8.0,0,0,0
2023,4,Azerbaijan Grand Prix,Mercedes,Lewis Hamilton,George Russell,38,313,6,8,8.0,5.0,1,1,1
2023,4,Azerbaijan Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,25,166,2,1,18.0,25.0,0,1,1
2023,4,Azerbaijan Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,33,238,1,2,25.0,18.0,1,0,1
2023,4,Azerbaijan Grand Prix,Williams,Alexander Albon,Logan Sargeant,27,62,12,16,0.0,0.0,1,1,1
2023,4,Azerbaijan Grand Prix,Williams,Logan Sargeant,Alexander Albon,22,3,16,12,0.0,0.0,0,0,0
2023,5,Miami Grand Prix,Alfa Romeo,Guanyu Zhou,Valtteri Bottas,23,26,16,13,0.0,0.0,0,0,0
2023,5,Miami Grand Prix,Alfa Romeo,Valtteri Bottas,Guanyu Zhou,33,204,13,16,0.0,0.0,1,1,1
2023,5,Miami Grand Prix,AlphaTauri,Nyck de Vries,Yuki Tsunoda,28,5,18,11,0.0,0.0,0,1,0
2023,5,Miami Grand Prix,AlphaTauri,Yuki Tsunoda,Nyck de Vries,22,47,11,18,0.0,0.0,1,0,1
2023,5,Miami Grand Prix,Alpine F1 Team,Esteban Ocon,Pierre Gasly,26,115,9,8,2.0,4.0,0,0,1
2023,5,Miami Grand Prix,Alpine F1 Team,Pierre Gasly,Esteban Ocon,27,112,8,9,4.0,2.0,1,1,1
2023,5,Miami Grand Prix,Aston Martin,Fernando Alonso,Lance Stroll,41,360,3,12,15.0,0.0,1,1,1
2023,5,Miami Grand Prix,Aston Martin,Lance Stroll,Fernando Alonso,24,126,12,3,0.0,15.0,0,0,0
2023,5,Miami Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,28,166,5,7,10.0,6.0,1,1,1
2023,5,Miami Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,25,106,7,5,6.0,10.0,0,0,0
2023,5,Miami Grand Prix,Haas F1 Team,Kevin Magnussen,Nico Hülkenberg,30,144,10,15,1.0,0.0,1,1,1
2023,5,Miami Grand Prix,Haas F1 Team,Nico Hülkenberg,Kevin Magnussen,35,185,15,10,0.0,1.0,0,0,0
2023,5,Miami Grand Prix,McLaren,Lando Norris,Oscar Piastri,23,85,17,19,0.0,0.0,1,1,1
2023,5,Miami Grand Prix,McLaren,Oscar Piastri,Lando Norris,22,4,19,17,0.0,0.0,0,0,0
2023,5,Miami Grand Prix,Mercedes,George Russell,Lewis Hamilton,25,86,4,6,12.0,8.0,1,1,1
2023,5,Miami Grand Prix,Mercedes,Lewis Hamilton,George Russell,38,314,6,4,8.0,12.0,0,0,0
2023,5,Miami Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,25,167,1,2,26.0,18.0,1,0,1
2023,5,Miami Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,33,239,2,1,18.0,26.0,0,1,1
2023,5,Miami Grand Prix,Williams,Alexander Albon,Logan Sargeant,27,63,14,20,0.0,0.0,1,1,1
2023,5,Miami Grand Prix,Williams,Logan Sargeant,Alexander Albon,22,4,20,14,0.0,0.0,0,0,0
2023,6,Monaco Grand Prix,Alfa Romeo,Guanyu Zhou,Valtteri Bottas,23,27,13,11,0.0,0.0,0,0,0
2023,6,Monaco Grand Prix,Alfa Romeo,Valtteri Bottas,Guanyu Zhou,33,205,11,13,0.0,0.0,1,1,1
2023,6,Monaco Grand Prix,AlphaTauri,Nyck de Vries,Yuki Tsunoda,28,6,12,15,0.0,0.0,1,0,1
2023,6,Monaco Grand Prix,AlphaTauri,Yuki Tsunoda,Nyck de Vries,23,48,15,12,0.0,0.0,0,1,0
2023,6,Monaco Grand Prix,Alpine F1 Team,Esteban Ocon,Pierre Gasly,26,116,3,7,15.0,6.0,1,1,1
2023,6,Monaco Grand Prix,Alpine F1 Team,Pierre Gasly,Esteban Ocon,27,113,7,3,6.0,15.0,0,0,0
2023,6,Monaco Grand Prix,Aston Martin,Fernando Alonso,Lance Stroll,41,361,,,,,,1,
2023,6,Monaco Grand Prix,Aston Martin,Lance Stroll,Fernando Alonso,24,127,,,,,,0,
2023,6,Monaco Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,28,167,8,6,4.0,8.0,0,0,0
2023,6,Monaco Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,25,107,6,8,8.0,4.0,1,1,1
2023,6,Monaco Grand Prix,Haas F1 Team,Kevin Magnussen,Nico Hülkenberg,30,145,,,,,,1,
2023,6,Monaco Grand Prix,Haas F1 Team,Nico Hülkenberg,Kevin Magnussen,35,186,,,,,,0,
2023,6,Monaco Grand Prix,McLaren,Lando Norris,Oscar Piastri,23,86,9,10,2.0,1.0,1,1,1
2023,6,Monaco Grand Prix,McLaren,Oscar Piastri,Lando Norris,22,5,10,9,1.0,2.0,0,0,1
2023,6,Monaco Grand Prix,Mercedes,George Russell,Lewis Hamilton,25,87,5,4,10.0,13.0,0,0,1
2023,6,Monaco Grand Prix,Mercedes,Lewis Hamilton,George Russell,38,315,4,5,13.0,10.0,1,1,1
2023,6,Monaco Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,25,168,1,16,25.0,0.0,1,1,1
2023,6,Monaco Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,33,240,16,1,0.0,25.0,0,0,0
2023,6,Monaco Grand Prix,Williams,Alexander Albon,Logan Sargeant,27,64,14,18,0.0,0.0,1,1,1
2023,6,Monaco Grand Prix,Williams,Logan Sargeant,Alexander Albon,22,5,18,14,0.0,0.0,0,0,0
2023,7,Spanish Grand Prix,Alfa Romeo,Guanyu Zhou,Valtteri Bottas,24,28,9,19,2.0,0.0,1,1,1
2023,7,Spanish Grand Prix,Alfa Romeo,Valtteri Bottas,Guanyu Zhou,33,206,19,9,0.0,2.0,0,0,0
2023,7,Spanish Grand Prix,AlphaTauri,Nyck de Vries,Yuki Tsunoda,28,7,14,12,0.0,0.0,0,1,0
2023,7,Spanish Grand Prix,AlphaTauri,Yuki Tsunoda,Nyck de Vries,23,49,12,14,0.0,0.0,1,0,1
2023,7,Spanish Grand Prix,Alpine F1 Team,Esteban Ocon,Pierre Gasly,26,117,8,10,4.0,1.0,1,0,1
2023,7,Spanish Grand Prix,Alpine F1 Team,Pierre Gasly,Esteban Ocon,27,114,10,8,1.0,4.0,0,1,0
2023,7,Spanish Grand Prix,Aston Martin,Fernando Alonso,Lance Stroll,41,362,7,6,6.0,8.0,0,0,1
2023,7,Spanish Grand Prix,Aston Martin,Lance Stroll,Fernando Alonso,24,128,6,7,8.0,6.0,1,1,1
2023,7,Spanish Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,28,168,5,11,10.0,0.0,1,1,1
2023,7,Spanish Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,25,108,11,5,0.0,10.0,0,0,0
2023,7,Spanish Grand Prix,Haas F1 Team,Kevin Magnussen,Nico Hülkenberg,30,146,18,15,0.0,0.0,0,0,0
2023,7,Spanish Grand Prix,Haas F1 Team,Nico Hülkenberg,Kevin Magnussen,35,187,15,18,0.0,0.0,1,1,1
2023,7,Spanish Grand Prix,McLaren,Lando Norris,Oscar Piastri,23,87,17,13,0.0,0.0,0,1,0
2023,7,Spanish Grand Prix,McLaren,Oscar Piastri,Lando Norris,22,6,13,17,0.0,0.0,1,0,1
2023,7,Spanish Grand Prix,Mercedes,George Russell,Lewis Hamilton,25,88,3,2,15.0,18.0,0,0,1
2023,7,Spanish Grand Prix,Mercedes,Lewis Hamilton,George Russell,38,316,2,3,18.0,15.0,1,1,1
2023,7,Spanish Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,25,169,1,4,26.0,12.0,1,1,1
2023,7,Spanish Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,33,241,4,1,12.0,26.0,0,0,0
2023,7,Spanish Grand Prix,Williams,Alexander Albon,Logan Sargeant,27,65,16,20,0.0,0.0,1,1,1
2023,7,Spanish Grand Prix,Williams,Logan Sargeant,Alexander Albon,22,6,20,16,0.0,0.0,0,0,0
2023,8,Canadian Grand Prix,Alfa Romeo,Guanyu Zhou,Valtteri Bottas,24,29,16,10,0.0,1.0,0,0,0
2023,8,Canadian Grand Prix,Alfa Romeo,Valtteri Bottas,Guanyu Zhou,33,207,10,16,1.0,0.0,1,1,1
2023,8,Canadian Grand Prix,AlphaTauri,Nyck de Vries,Yuki Tsunoda,28,8,18,14,0.0,0.0,0,0,0
2023,8,Canadian Grand Prix,AlphaTauri,Yuki Tsunoda,Nyck de Vries,23,50,14,18,0.0,0.0,1,1,1
2023,8,Canadian Grand Prix,Alpine F1 Team,Esteban Ocon,Pierre Gasly,26,118,8,12,4.0,0.0,1,1,1
2023,8,Canadian Grand Prix,Alpine F1 Team,Pierre Gasly,Esteban Ocon,27,115,12,8,0.0,4.0,0,0,0
2023,8,Canadian Grand Prix,Aston Martin,Fernando Alonso,Lance Stroll,41,363,2,9,18.0,2.0,1,1,1
2023,8,Canadian Grand Prix,Aston Martin,Lance Stroll,Fernando Alonso,24,129,9,2,2.0,18.0,0,0,0
2023,8,Canadian Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,28,169,5,4,10.0,12.0,0,1,1
2023,8,Canadian Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,25,109,4,5,12.0,10.0,1,0,1
2023,8,Canadian Grand Prix,Haas F1 Team,Kevin Magnussen,Nico Hülkenberg,30,147,17,15,0.0,0.0,0,0,0
2023,8,Canadian Grand Prix,Haas F1 Team,Nico Hülkenberg,Kevin Magnussen,35,188,15,17,0.0,0.0,1,1,1
2023,8,Canadian Grand Prix,McLaren,Lando Norris,Oscar Piastri,23,88,13,11,0.0,0.0,0,1,0
2023,8,Canadian Grand Prix,McLaren,Oscar Piastri,Lando Norris,22,7,11,13,0.0,0.0,1,0,1
2023,8,Canadian Grand Prix,Mercedes,George Russell,Lewis Hamilton,25,89,,,,,,0,
2023,8,Canadian Grand Prix,Mercedes,Lewis Hamilton,George Russell,38,317,,,,,,1,
2023,8,Canadian Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,25,170,1,6,25.0,9.0,1,1,1
2023,8,Canadian Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,33,242,6,1,9.0,25.0,0,0,0
2023,8,Canadian Grand Prix,Williams,Alexander Albon,Logan Sargeant,27,66,,,,,,1,
2023,8,Canadian Grand Prix,Williams,Logan Sargeant,Alexander Albon,22,7,,,,,,0,
2023,9,Austrian Grand Prix,Alfa Romeo,Guanyu Zhou,Valtteri Bottas,24,30,12,15,0.0,0.0,1,0,1
2023,9,Austrian Grand Prix,Alfa Romeo,Valtteri Bottas,Guanyu Zhou,33,208,15,12,0.0,0.0,0,1,0
2023,9,Austrian Grand Prix,AlphaTauri,Nyck de Vries,Yuki Tsunoda,28,9,17,19,0.0,0.0,1,0,1
2023,9,Austrian Grand Prix,AlphaTauri,Yuki Tsunoda,Nyck de Vries,23,51,19,17,0.0,0.0,0,1,0
2023,9,Austrian Grand Prix,Alpine F1 Team,Esteban Ocon,Pierre Gasly,26,119,14,10,0.0,1.0,0,0,0
2023,9,Austrian Grand Prix,Alpine F1 Team,Pierre Gasly,Esteban Ocon,27,116,10,14,1.0,0.0,1,1,1
2023,9,Austrian Grand Prix,Aston Martin,Fernando Alonso,Lance Stroll,41,364,5,9,10.0,2.0,1,0,1
2023,9,Austrian Grand Prix,Aston Martin,Lance Stroll,Fernando Alonso,24,130,9,5,2.0,10.0,0,1,0
2023,9,Austrian Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,28,170,6,2,8.0,18.0,0,0,0
2023,9,Austrian Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,25,110,2,6,18.0,8.0,1,1,1
2023,9,Austrian Grand Prix,Haas F1 Team,Kevin Magnussen,Nico Hülkenberg,30,148,,,,,,0,
2023,9,Austrian Grand Prix,Haas F1 Team,Nico Hülkenberg,Kevin Magnussen,35,189,,,,,,1,
2023,9,Austrian Grand Prix,McLaren,Lando Norris,Oscar Piastri,23,89,4,16,12.0,0.0,1,1,1
2023,9,Austrian Grand Prix,McLaren,Oscar Piastri,Lando Norris,22,8,16,4,0.0,12.0,0,0,0
2023,9,Austrian Grand Prix,Mercedes,George Russell,Lewis Hamilton,25,90,7,8,6.0,4.0,1,0,1
2023,9,Austrian Grand Prix,Mercedes,Lewis Hamilton,George Russell,38,318,8,7,4.0,6.0,0,1,1
2023,9,Austrian Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,25,171,1,3,26.0,15.0,1,1,1
2023,9,Austrian Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,33,243,3,1,15.0,26.0,0,0,0
2023,9,Austrian Grand Prix,Williams,Alexander Albon,Logan Sargeant,27,67,11,13,0.0,0.0,1,1,1
2023,9,Austrian Grand Prix,Williams,Logan Sargeant,Alexander Albon,22,8,13,11,0.0,0.0,0,0,0
2023,10,British Grand Prix,Alfa Romeo,Guanyu Zhou,Valtteri Bottas,24,31,15,12,0.0,0.0,0,,0
2023,10,British Grand Prix,Alfa Romeo,Valtteri Bottas,Guanyu Zhou,33,209,12,15,0.0,0.0,1,,1
2023,10,British Grand Prix,AlphaTauri,Nyck de Vries,Yuki Tsunoda,28,10,17,16,0.0,0.0,0,0,1
2023,10,British Grand Prix,AlphaTauri,Yuki Tsunoda,Nyck de Vries,23,52,16,17,0.0,0.0,1,1,1
2023,10,British Grand Prix,Alpine F1 Team,Esteban Ocon,Pierre Gasly,26,120,,,,,,0,
2023,10,British Grand Prix,Alpine F1 Team,Pierre Gasly,Esteban Ocon,27,117,,,,,,1,
2023,10,British Grand Prix,Aston Martin,Fernando Alonso,Lance Stroll,41,365,7,14,6.0,0.0,1,1,1
2023,10,British Grand Prix,Aston Martin,Lance Stroll,Fernando Alonso,24,131,14,7,0.0,6.0,0,0,0
2023,10,British Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,28,171,10,9,1.0,2.0,0,0,1
2023,10,British Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,25,111,9,10,2.0,1.0,1,1,1
2023,10,British Grand Prix,Haas F1 Team,Kevin Magnussen,Nico Hülkenberg,30,149,,,,,,0,
2023,10,British Grand Prix,Haas F1 Team,Nico Hülkenberg,Kevin Magnussen,35,190,,,,,,1,
2023,10,British Grand Prix,McLaren,Lando Norris,Oscar Piastri,23,90,2,4,18.0,12.0,1,1,1
2023,10,British Grand Prix,McLaren,Oscar Piastri,Lando Norris,22,9,4,2,12.0,18.0,0,0,0
2023,10,British Grand Prix,Mercedes,George Russell,Lewis Hamilton,25,91,5,3,10.0,15.0,0,1,0
2023,10,British Grand Prix,Mercedes,Lewis Hamilton,George Russell,38,319,3,5,15.0,10.0,1,0,1
2023,10,British Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,25,172,1,6,26.0,8.0,1,1,1
2023,10,British Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,33,244,6,1,8.0,26.0,0,0,0
2023,10,British Grand Prix,Williams,Alexander Albon,Logan Sargeant,27,68,8,11,4.0,0.0,1,1,1
2023,10,British Grand Prix,Williams,Logan Sargeant,Alexander Albon,22,9,11,8,0.0,4.0,0,0,0
2023,11,Hungarian Grand Prix,Alfa Romeo,Guanyu Zhou,Valtteri Bottas,24,32,16,12,0.0,0.0,0,1,0
2023,11,Hungarian Grand Prix,Alfa Romeo,Valtteri Bottas,Guanyu Zhou,33,210,12,16,0.0,0.0,1,0,1
2023,11,Hungarian Grand Prix,AlphaTauri,Daniel Ricciardo,Yuki Tsunoda,34,232,13,15,0.0,0.0,1,1,1
2023,11,Hungarian Grand Prix,AlphaTauri,Yuki Tsunoda,Daniel Ricciardo,23,53,15,13,0.0,0.0,0,0,0
2023,11,Hungarian Grand Prix,Alpine F1 Team,Esteban Ocon,Pierre Gasly,26,121,,,,,,1,
2023,11,Hungarian Grand Prix,Alpine F1 Team,Pierre Gasly,Esteban Ocon,27,118,,,,,,0,
2023,11,Hungarian Grand Prix,Aston Martin,Fernando Alonso,Lance Stroll,41,366,9,10,2.0,1.0,1,1,1
2023,11,Hungarian Grand Prix,Aston Martin,Lance Stroll,Fernando Alonso,24,132,10,9,1.0,2.0,0,0,1
2023,11,Hungarian Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,28,172,8,7,4.0,6.0,0,0,1
2023,11,Hungarian Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,25,112,7,8,6.0,4.0,1,1,1
2023,11,Hungarian Grand Prix,Haas F1 Team,Kevin Magnussen,Nico Hülkenberg,30,150,17,14,0.0,0.0,0,0,0
2023,11,Hungarian Grand Prix,Haas F1 Team,Nico Hülkenberg,Kevin Magnussen,35,191,14,17,0.0,0.0,1,1,1
2023,11,Hungarian Grand Prix,McLaren,Lando Norris,Oscar Piastri,23,91,2,5,18.0,10.0,1,1,1
2023,11,Hungarian Grand Prix,McLaren,Oscar Piastri,Lando Norris,22,10,5,2,10.0,18.0,0,0,0
2023,11,Hungarian Grand Prix,Mercedes,George Russell,Lewis Hamilton,25,92,6,4,8.0,12.0,0,0,0
2023,11,Hungarian Grand Prix,Mercedes,Lewis Hamilton,George Russell,38,320,4,6,12.0,8.0,1,1,1
2023,11,Hungarian Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,25,173,1,3,26.0,15.0,1,1,1
2023,11,Hungarian Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,33,245,3,1,15.0,26.0,0,0,0
2023,11,Hungarian Grand Prix,Williams,Alexander Albon,Logan Sargeant,27,69,,,,,,1,
2023,11,Hungarian Grand Prix,Williams,Logan Sargeant,Alexander Albon,22,10,,,,,,0,
2023,12,Belgian Grand Prix,Alfa Romeo,Guanyu Zhou,Valtteri Bottas,24,33,13,12,0.0,0.0,0,0,1
2023,12,Belgian Grand Prix,Alfa Romeo,Valtteri Bottas,Guanyu Zhou,33,211,12,13,0.0,0.0,1,1,1
2023,12,Belgian Grand Prix,AlphaTauri,Daniel Ricciardo,Yuki Tsunoda,34,233,16,10,0.0,1.0,0,0,0
2023,12,Belgian Grand Prix,AlphaTauri,Yuki Tsunoda,Daniel Ricciardo,23,54,10,16,1.0,0.0,1,1,1
2023,12,Belgian Grand Prix,Alpine F1 Team,Esteban Ocon,Pierre Gasly,26,122,8,11,4.0,0.0,1,0,1
2023,12,Belgian Grand Prix,Alpine F1 Team,Pierre Gasly,Esteban Ocon,27,119,11,8,0.0,4.0,0,1,0
2023,12,Belgian Grand Prix,Aston Martin,Fernando Alonso,Lance Stroll,42,367,5,9,10.0,2.0,1,1,1
2023,12,Belgian Grand Prix,Aston Martin,Lance Stroll,Fernando Alonso,24,133,9,5,2.0,10.0,0,0,0
2023,12,Belgian Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,28,173,,,,,,0,
2023,12,Belgian Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,25,113,,,,,,1,
2023,12,Belgian Grand Prix,Haas F1 Team,Kevin Magnussen,Nico Hülkenberg,30,151,15,18,0.0,0.0,1,1,1
2023,12,Belgian Grand Prix,Haas F1 Team,Nico Hülkenberg,Kevin Magnussen,35,192,18,15,0.0,0.0,0,0,0
2023,12,Belgian Grand Prix,McLaren,Lando Norris,Oscar Piastri,23,92,,,,,,0,
2023,12,Belgian Grand Prix,McLaren,Oscar Piastri,Lando Norris,22,11,,,,,,1,
2023,12,Belgian Grand Prix,Mercedes,George Russell,Lewis Hamilton,25,93,6,4,8.0,13.0,0,0,0
2023,12,Belgian Grand Prix,Mercedes,Lewis Hamilton,George Russell,38,321,4,6,13.0,8.0,1,1,1
2023,12,Belgian Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,25,174,1,2,25.0,18.0,1,1,1
2023,12,Belgian Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,33,246,2,1,18.0,25.0,0,0,1
2023,12,Belgian Grand Prix,Williams,Alexander Albon,Logan Sargeant,27,70,14,17,0.0,0.0,1,1,1
2023,12,Belgian Grand Prix,Williams,Logan Sargeant,Alexander Albon,22,11,17,14,0.0,0.0,0,0,0
2023,13,Dutch Grand Prix,Alfa Romeo,Guanyu Zhou,Valtteri Bottas,24,34,,,,,,1,
2023,13,Dutch Grand Prix,Alfa Romeo,Valtteri Bottas,Guanyu Zhou,33,212,,,,,,0,
2023,13,Dutch Grand Prix,AlphaTauri,Liam Lawson,Yuki Tsunoda,21,0,13,15,0.0,0.0,1,0,1
2023,13,Dutch Grand Prix,AlphaTauri,Yuki Tsunoda,Liam Lawson,23,55,15,13,0.0,0.0,0,1,0
2023,13,Dutch Grand Prix,Alpine F1 Team,Esteban Ocon,Pierre Gasly,26,123,10,3,1.0,15.0,0,0,0
2023,13,Dutch Grand Prix,Alpine F1 Team,Pierre Gasly,Esteban Ocon,27,120,3,10,15.0,1.0,1,1,1
2023,13,Dutch Grand Prix,Aston Martin,Fernando Alonso,Lance Stroll,42,368,2,11,19.0,0.0,1,1,1
2023,13,Dutch Grand Prix,Aston Martin,Lance Stroll,Fernando Alonso,24,134,11,2,0.0,19.0,0,0,0
2023,13,Dutch Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,28,174,,,,,,1,
2023,13,Dutch Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,25,114,,,,,,0,
2023,13,Dutch Grand Prix,Haas F1 Team,Kevin Magnussen,Nico Hülkenberg,30,152,16,12,0.0,0.0,0,0,0
2023,13,Dutch Grand Prix,Haas F1 Team,Nico Hülkenberg,Kevin Magnussen,36,193,12,16,0.0,0.0,1,1,1
2023,13,Dutch Grand Prix,McLaren,Lando Norris,Oscar Piastri,23,93,7,9,6.0,2.0,1,1,1
2023,13,Dutch Grand Prix,McLaren,Oscar Piastri,Lando Norris,22,12,9,7,2.0,6.0,0,0,0
2023,13,Dutch Grand Prix,Mercedes,George Russell,Lewis Hamilton,25,94,17,6,0.0,8.0,0,1,0
2023,13,Dutch Grand Prix,Mercedes,Lewis Hamilton,George Russell,38,322,6,17,8.0,0.0,1,0,1
2023,13,Dutch Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,25,175,1,4,25.0,12.0,1,1,1
2023,13,Dutch Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,33,247,4,1,12.0,25.0,0,0,0
2023,13,Dutch Grand Prix,Williams,Alexander Albon,Logan Sargeant,27,71,,,,,,1,
2023,13,Dutch Grand Prix,Williams,Logan Sargeant,Alexander Albon,22,12,,,,,,0,
2023,14,Italian Grand Prix,Alfa Romeo,Guanyu Zhou,Valtteri Bottas,24,35,14,10,0.0,1.0,0,0,0
2023,14,Italian Grand Prix,Alfa Romeo,Valtteri Bottas,Guanyu Zhou,34,213,10,14,1.0,0.0,1,1,1
2023,14,Italian Grand Prix,AlphaTauri,Liam Lawson,Yuki Tsunoda,21,1,,,,,,0,
2023,14,Italian Grand Prix,AlphaTauri,Yuki Tsunoda,Liam Lawson,23,56,,,,,,1,
2023,14,Italian Grand Prix,Alpine F1 Team,Esteban Ocon,Pierre Gasly,26,124,,,,,,0,
2023,14,Italian Grand Prix,Alpine F1 Team,Pierre Gasly,Esteban Ocon,27,121,,,,,,1,
2023,14,Italian Grand Prix,Aston Martin,Fernando Alonso,Lance Stroll,42,369,9,16,2.0,0.0,1,1,1
2023,14,Italian Grand Prix,Aston Martin,Lance Stroll,Fernando Alonso,24,135,16,9,0.0,2.0,0,0,0
2023,14,Italian Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,29,175,3,4,15.0,12.0,1,1,1
2023,14,Italian Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,25,115,4,3,12.0,15.0,0,0,1
2023,14,Italian Grand Prix,Haas F1 Team,Kevin Magnussen,Nico Hülkenberg,30,153,18,17,0.0,0.0,0,0,1
2023,14,Italian Grand Prix,Haas F1 Team,Nico Hülkenberg,Kevin Magnussen,36,194,17,18,0.0,0.0,1,1,1
2023,14,Italian Grand Prix,McLaren,Lando Norris,Oscar Piastri,23,94,8,12,4.0,0.0,1,0,1
2023,14,Italian Grand Prix,McLaren,Oscar Piastri,Lando Norris,22,13,12,8,0.0,4.0,0,1,0
2023,14,Italian Grand Prix,Mercedes,George Russell,Lewis Hamilton,25,95,5,6,10.0,8.0,1,1,1
2023,14,Italian Grand Prix,Mercedes,Lewis Hamilton,George Russell,38,323,6,5,8.0,10.0,0,0,1
2023,14,Italian Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,25,176,1,2,25.0,18.0,1,1,1
2023,14,Italian Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,33,248,2,1,18.0,25.0,0,0,1
2023,14,Italian Grand Prix,Williams,Alexander Albon,Logan Sargeant,27,72,7,13,6.0,0.0,1,1,1
2023,14,Italian Grand Prix,Williams,Logan Sargeant,Alexander Albon,22,13,13,7,0.0,6.0,0,0,0
2023,15,Singapore Grand Prix,Alfa Romeo,Guanyu Zhou,Valtteri Bottas,24,36,,,,,,0,
2023,15,Singapore Grand Prix,Alfa Romeo,Valtteri Bottas,Guanyu Zhou,34,214,,,,,,1,
2023,15,Singapore Grand Prix,AlphaTauri,Liam Lawson,Yuki Tsunoda,21,2,,,,,,1,
2023,15,Singapore Grand Prix,AlphaTauri,Yuki Tsunoda,Liam Lawson,23,56,,,,,,0,
2023,15,Singapore Grand Prix,Alpine F1 Team,Esteban Ocon,Pierre Gasly,27,125,,,,,,1,
2023,15,Singapore Grand Prix,Alpine F1 Team,Pierre Gasly,Esteban Ocon,27,122,,,,,,0,
2023,15,Singapore Grand Prix,Aston Martin,Fernando Alonso,Lance Stroll,42,370,,,,,,1,
2023,15,Singapore Grand Prix,Aston Martin,Lance Stroll,Fernando Alonso,24,136,,,,,,0,
2023,15,Singapore Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,29,176,1,4,25.0,12.0,1,1,1
2023,15,Singapore Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,25,116,4,1,12.0,25.0,0,0,0
2023,15,Singapore Grand Prix,Haas F1 Team,Kevin Magnussen,Nico Hülkenberg,30,154,10,13,1.0,0.0,1,1,1
2023,15,Singapore Grand Prix,Haas F1 Team,Nico Hülkenberg,Kevin Magnussen,36,195,13,10,0.0,1.0,0,0,0
2023,15,Singapore Grand Prix,McLaren,Lando Norris,Oscar Piastri,23,95,2,7,18.0,6.0,1,1,1
2023,15,Singapore Grand Prix,McLaren,Oscar Piastri,Lando Norris,22,14,7,2,6.0,18.0,0,0,0
2023,15,Singapore Grand Prix,Mercedes,George Russell,Lewis Hamilton,25,96,,,,,,1,
2023,15,Singapore Grand Prix,Mercedes,Lewis Hamilton,George Russell,38,324,,,,,,0,
2023,15,Singapore Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,25,177,5,8,10.0,4.0,1,1,1
2023,15,Singapore Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,33,249,8,5,4.0,10.0,0,0,0
2023,15,Singapore Grand Prix,Williams,Alexander Albon,Logan Sargeant,27,73,11,14,0.0,0.0,1,1,1
2023,15,Singapore Grand Prix,Williams,Logan Sargeant,Alexander Albon,22,14,14,11,0.0,0.0,0,0,0
2023,16,Japanese Grand Prix,Alfa Romeo,Guanyu Zhou,Valtteri Bottas,24,37,,,,,,0,
2023,16,Japanese Grand Prix,Alfa Romeo,Valtteri Bottas,Guanyu Zhou,34,215,,,,,,1,
2023,16,Japanese Grand Prix,AlphaTauri,Liam Lawson,Yuki Tsunoda,21,3,11,12,0.0,0.0,1,0,1
2023,16,Japanese Grand Prix,AlphaTauri,Yuki Tsunoda,Liam Lawson,23,57,12,11,0.0,0.0,0,1,1
2023,16,Japanese Grand Prix,Alpine F1 Team,Esteban Ocon,Pierre Gasly,27,126,9,10,2.0,1.0,1,0,1
2023,16,Japanese Grand Prix,Alpine F1 Team,Pierre Gasly,Esteban Ocon,27,123,10,9,1.0,2.0,0,1,1
2023,16,Japanese Grand Prix,Aston Martin,Fernando Alonso,Lance Stroll,42,371,,,,,,1,
2023,16,Japanese Grand Prix,Aston Martin,Lance Stroll,Fernando Alonso,24,136,,,,,,0,
2023,16,Japanese Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,29,177,6,4,8.0,12.0,0,0,0
2023,16,Japanese Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,25,117,4,6,12.0,8.0,1,1,1
2023,16,Japanese Grand Prix,Haas F1 Team,Kevin Magnussen,Nico Hülkenberg,30,155,15,14,0.0,0.0,0,1,1
2023,16,Japanese Grand Prix,Haas F1 Team,Nico Hülkenberg,Kevin Magnussen,36,196,14,15,0.0,0.0,1,0,1
2023,16,Japanese Grand Prix,McLaren,Lando Norris,Oscar Piastri,23,96,2,3,18.0,15.0,1,0,1
2023,16,Japanese Grand Prix,McLaren,Oscar Piastri,Lando Norris,22,15,3,2,15.0,18.0,0,1,1
2023,16,Japanese Grand Prix,Mercedes,George Russell,Lewis Hamilton,25,97,7,5,6.0,10.0,0,0,0
2023,16,Japanese Grand Prix,Mercedes,Lewis Hamilton,George Russell,38,325,5,7,10.0,6.0,1,1,1
2023,16,Japanese Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,25,178,,,,,,1,
2023,16,Japanese Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,33,250,,,,,,0,
2023,17,Qatar Grand Prix,Alfa Romeo,Guanyu Zhou,Valtteri Bottas,24,38,9,8,2.0,4.0,0,0,1
2023,17,Qatar Grand Prix,Alfa Romeo,Valtteri Bottas,Guanyu Zhou,34,216,8,9,4.0,2.0,1,1,1
2023,17,Qatar Grand Prix,AlphaTauri,Liam Lawson,Yuki Tsunoda,21,4,17,15,0.0,0.0,0,0,0
2023,17,Qatar Grand Prix,AlphaTauri,Yuki Tsunoda,Liam Lawson,23,58,15,17,0.0,0.0,1,1,1
2023,17,Qatar Grand Prix,Alpine F1 Team,Esteban Ocon,Pierre Gasly,27,127,7,12,6.0,0.0,1,0,1
2023,17,Qatar Grand Prix,Alpine F1 Team,Pierre Gasly,Esteban Ocon,27,124,12,7,0.0,6.0,0,1,0
2023,17,Qatar Grand Prix,Aston Martin,Fernando Alonso,Lance Stroll,42,372,6,11,8.0,0.0,1,1,1
2023,17,Qatar Grand Prix,Aston Martin,Lance Stroll,Fernando Alonso,24,137,11,6,0.0,8.0,0,0,0
2023,17,Qatar Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,29,178,,,,,,0,
2023,17,Qatar Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,25,118,,,,,,1,
2023,17,Qatar Grand Prix,Haas F1 Team,Kevin Magnussen,Nico Hülkenberg,31,156,14,16,0.0,0.0,1,0,1
2023,17,Qatar Grand Prix,Haas F1 Team,Nico Hülkenberg,Kevin Magnussen,36,197,16,14,0.0,0.0,0,1,0
2023,17,Qatar Grand Prix,McLaren,Lando Norris,Oscar Piastri,23,97,3,2,15.0,18.0,0,0,1
2023,17,Qatar Grand Prix,McLaren,Oscar Piastri,Lando Norris,22,16,2,3,18.0,15.0,1,1,1
2023,17,Qatar Grand Prix,Mercedes,George Russell,Lewis Hamilton,25,98,,,,,,1,
2023,17,Qatar Grand Prix,Mercedes,Lewis Hamilton,George Russell,38,326,,,,,,0,
2023,17,Qatar Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,26,179,1,10,26.0,1.0,1,1,1
2023,17,Qatar Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,33,251,10,1,1.0,26.0,0,0,0
2023,17,Qatar Grand Prix,Williams,Alexander Albon,Logan Sargeant,27,75,,,,,,1,
2023,17,Qatar Grand Prix,Williams,Logan Sargeant,Alexander Albon,22,16,,,,,,0,
2023,18,United States Grand Prix,Alfa Romeo,Guanyu Zhou,Valtteri Bottas,24,39,13,12,0.0,0.0,0,1,1
2023,18,United States Grand Prix,Alfa Romeo,Valtteri Bottas,Guanyu Zhou,34,217,12,13,0.0,0.0,1,0,1
2023,18,United States Grand Prix,AlphaTauri,Daniel Ricciardo,Yuki Tsunoda,34,234,15,8,0.0,5.0,0,0,0
2023,18,United States Grand Prix,AlphaTauri,Yuki Tsunoda,Daniel Ricciardo,23,59,8,15,5.0,0.0,1,1,1
2023,18,United States Grand Prix,Alpine F1 Team,Esteban Ocon,Pierre Gasly,27,128,,,,,,0,
2023,18,United States Grand Prix,Alpine F1 Team,Pierre Gasly,Esteban Ocon,27,125,,,,,,1,
2023,18,United States Grand Prix,Aston Martin,Fernando Alonso,Lance Stroll,42,373,,,,,,1,
2023,18,United States Grand Prix,Aston Martin,Lance Stroll,Fernando Alonso,24,138,,,,,,0,
2023,18,United States Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,29,178,,,,,,0,
2023,18,United States Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,26,119,,,,,,1,
2023,18,United States Grand Prix,Haas F1 Team,Kevin Magnussen,Nico Hülkenberg,31,157,14,11,0.0,0.0,0,1,0
2023,18,United States Grand Prix,Haas F1 Team,Nico Hülkenberg,Kevin Magnussen,36,198,11,14,0.0,0.0,1,0,1
2023,18,United States Grand Prix,McLaren,Lando Norris,Oscar Piastri,23,98,,,,,,1,
2023,18,United States Grand Prix,McLaren,Oscar Piastri,Lando Norris,22,17,,,,,,0,
2023,18,United States Grand Prix,Mercedes,George Russell,Lewis Hamilton,25,99,,,,,,0,
2023,18,United States Grand Prix,Mercedes,Lewis Hamilton,George Russell,38,327,,,,,,1,
2023,18,United States Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,26,180,1,4,25.0,12.0,1,1,1
2023,18,United States Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,33,252,4,1,12.0,25.0,0,0,0
2023,18,United States Grand Prix,Williams,Alexander Albon,Logan Sargeant,27,76,9,10,2.0,1.0,1,1,1
2023,18,United States Grand Prix,Williams,Logan Sargeant,Alexander Albon,22,17,10,9,1.0,2.0,0,0,1
2023,19,Mexico City Grand Prix,Alfa Romeo,Guanyu Zhou,Valtteri Bottas,24,40,14,15,0.0,0.0,1,0,1
2023,19,Mexico City Grand Prix,Alfa Romeo,Valtteri Bottas,Guanyu Zhou,34,218,15,14,0.0,0.0,0,1,1
2023,19,Mexico City Grand Prix,AlphaTauri,Daniel Ricciardo,Yuki Tsunoda,34,235,7,12,6.0,0.0,1,1,1
2023,19,Mexico City Grand Prix,AlphaTauri,Yuki Tsunoda,Daniel Ricciardo,23,60,12,7,0.0,6.0,0,0,0
2023,19,Mexico City Grand Prix,Alpine F1 Team,Esteban Ocon,Pierre Gasly,27,129,10,11,1.0,0.0,1,0,1
2023,19,Mexico City Grand Prix,Alpine F1 Team,Pierre Gasly,Esteban Ocon,27,126,11,10,0.0,1.0,0,1,1
2023,19,Mexico City Grand Prix,Aston Martin,Fernando Alonso,Lance Stroll,42,374,,,,,,1,
2023,19,Mexico City Grand Prix,Aston Martin,Lance Stroll,Fernando Alonso,25,139,,,,,,0,
2023,19,Mexico City Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,29,179,4,3,12.0,15.0,0,0,1
2023,19,Mexico City Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,26,120,3,4,15.0,12.0,1,1,1
2023,19,Mexico City Grand Prix,Haas F1 Team,Kevin Magnussen,Nico Hülkenberg,31,158,,,,,,0,
2023,19,Mexico City Grand Prix,Haas F1 Team,Nico Hülkenberg,Kevin Magnussen,36,199,,,,,,1,
2023,19,Mexico City Grand Prix,McLaren,Lando Norris,Oscar Piastri,23,99,5,8,10.0,4.0,1,0,1
2023,19,Mexico City Grand Prix,McLaren,Oscar Piastri,Lando Norris,22,18,8,5,4.0,10.0,0,1,0
2023,19,Mexico City Grand Prix,Mercedes,George Russell,Lewis Hamilton,25,100,6,2,8.0,19.0,0,0,0
2023,19,Mexico City Grand Prix,Mercedes,Lewis Hamilton,George Russell,38,328,2,6,19.0,8.0,1,1,1
2023,19,Mexico City Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,26,181,,,,,,1,
2023,19,Mexico City Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,33,253,,,,,,0,
2023,20,São Paulo Grand Prix,Alfa Romeo,Guanyu Zhou,Valtteri Bottas,24,41,,,,,,0,
2023,20,São Paulo Grand Prix,Alfa Romeo,Valtteri Bottas,Guanyu Zhou,34,219,,,,,,1,
2023,20,São Paulo Grand Prix,AlphaTauri,Daniel Ricciardo,Yuki Tsunoda,34,236,13,9,0.0,2.0,0,0,0
2023,20,São Paulo Grand Prix,AlphaTauri,Yuki Tsunoda,Daniel Ricciardo,23,61,9,13,2.0,0.0,1,1,1
2023,20,São Paulo Grand Prix,Alpine F1 Team,Esteban Ocon,Pierre Gasly,27,130,10,7,1.0,6.0,0,1,0
2023,20,São Paulo Grand Prix,Alpine F1 Team,Pierre Gasly,Esteban Ocon,27,127,7,10,6.0,1.0,1,0,1
2023,20,São Paulo Grand Prix,Aston Martin,Fernando Alonso,Lance Stroll,42,374,3,5,15.0,10.0,1,0,1
2023,20,São Paulo Grand Prix,Aston Martin,Lance Stroll,Fernando Alonso,25,140,5,3,10.0,15.0,0,1,0
2023,20,São Paulo Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,29,180,,,,,,0,
2023,20,São Paulo Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,26,121,,,,,,1,
2023,20,São Paulo Grand Prix,Haas F1 Team,Kevin Magnussen,Nico Hülkenberg,31,159,,,,,,0,
2023,20,São Paulo Grand Prix,Haas F1 Team,Nico Hülkenberg,Kevin Magnussen,36,200,,,,,,1,
2023,20,São Paulo Grand Prix,McLaren,Lando Norris,Oscar Piastri,23,100,2,14,19.0,0.0,1,1,1
2023,20,São Paulo Grand Prix,McLaren,Oscar Piastri,Lando Norris,22,19,14,2,0.0,19.0,0,0,0
2023,20,São Paulo Grand Prix,Mercedes,George Russell,Lewis Hamilton,25,101,,,,,,0,
2023,20,São Paulo Grand Prix,Mercedes,Lewis Hamilton,George Russell,38,329,,,,,,1,
2023,20,São Paulo Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,26,182,1,4,25.0,12.0,1,1,1
2023,20,São Paulo Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,33,254,4,1,12.0,25.0,0,0,0
2023,20,São Paulo Grand Prix,Williams,Alexander Albon,Logan Sargeant,27,78,,,,,,1,
2023,20,São Paulo Grand Prix,Williams,Logan Sargeant,Alexander Albon,22,19,,,,,,0,
2023,21,Las Vegas Grand Prix,Alfa Romeo,Guanyu Zhou,Valtteri Bottas,24,42,15,17,0.0,0.0,1,0,1
2023,21,Las Vegas Grand Prix,Alfa Romeo,Valtteri Bottas,Guanyu Zhou,34,220,17,15,0.0,0.0,0,1,0
2023,21,Las Vegas Grand Prix,AlphaTauri,Daniel Ricciardo,Yuki Tsunoda,34,237,,,,,,1,
2023,21,Las Vegas Grand Prix,AlphaTauri,Yuki Tsunoda,Daniel Ricciardo,23,62,,,,,,0,
2023,21,Las Vegas Grand Prix,Alpine F1 Team,Esteban Ocon,Pierre Gasly,27,131,4,11,12.0,0.0,1,0,1
2023,21,Las Vegas Grand Prix,Alpine F1 Team,Pierre Gasly,Esteban Ocon,27,128,11,4,0.0,12.0,0,1,0
2023,21,Las Vegas Grand Prix,Aston Martin,Fernando Alonso,Lance Stroll,42,375,9,5,2.0,10.0,0,1,0
2023,21,Las Vegas Grand Prix,Aston Martin,Lance Stroll,Fernando Alonso,25,141,5,9,10.0,2.0,1,0,1
2023,21,Las Vegas Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,29,181,6,2,8.0,18.0,0,0,0
2023,21,Las Vegas Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,26,121,2,6,18.0,8.0,1,1,1
2023,21,Las Vegas Grand Prix,Haas F1 Team,Kevin Magnussen,Nico Hülkenberg,31,160,,,,,,1,
2023,21,Las Vegas Grand Prix,Haas F1 Team,Nico Hülkenberg,Kevin Magnussen,36,201,,,,,,0,
2023,21,Las Vegas Grand Prix,McLaren,Lando Norris,Oscar Piastri,24,101,,,,,,1,
2023,21,Las Vegas Grand Prix,McLaren,Oscar Piastri,Lando Norris,22,20,,,,,,0,
2023,21,Las Vegas Grand Prix,Mercedes,George Russell,Lewis Hamilton,25,102,8,7,4.0,6.0,0,1,1
2023,21,Las Vegas Grand Prix,Mercedes,Lewis Hamilton,George Russell,38,330,7,8,6.0,4.0,1,0,1
2023,21,Las Vegas Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,26,183,1,3,25.0,15.0,1,1,1
2023,21,Las Vegas Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,33,255,3,1,15.0,25.0,0,0,0
2023,21,Las Vegas Grand Prix,Williams,Alexander Albon,Logan Sargeant,27,79,12,16,0.0,0.0,1,1,1
2023,21,Las Vegas Grand Prix,Williams,Logan Sargeant,Alexander Albon,22,20,16,12,0.0,0.0,0,0,0
2023,22,Abu Dhabi Grand Prix,Alfa Romeo,Guanyu Zhou,Valtteri Bottas,24,43,17,19,0.0,0.0,1,0,1
2023,22,Abu Dhabi Grand Prix,Alfa Romeo,Valtteri Bottas,Guanyu Zhou,34,221,19,17,0.0,0.0,0,1,0
2023,22,Abu Dhabi Grand Prix,AlphaTauri,Daniel Ricciardo,Yuki Tsunoda,34,238,11,8,0.0,4.0,0,0,0
2023,22,Abu Dhabi Grand Prix,AlphaTauri,Yuki Tsunoda,Daniel Ricciardo,23,63,8,11,4.0,0.0,1,1,1
2023,22,Abu Dhabi Grand Prix,Alpine F1 Team,Esteban Ocon,Pierre Gasly,27,132,12,13,0.0,0.0,1,0,1
2023,22,Abu Dhabi Grand Prix,Alpine F1 Team,Pierre Gasly,Esteban Ocon,27,129,13,12,0.0,0.0,0,1,1
2023,22,Abu Dhabi Grand Prix,Aston Martin,Fernando Alonso,Lance Stroll,42,376,7,10,6.0,1.0,1,1,1
2023,22,Abu Dhabi Grand Prix,Aston Martin,Lance Stroll,Fernando Alonso,25,142,10,7,1.0,6.0,0,0,0
2023,22,Abu Dhabi Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,29,182,,,,,,0,
2023,22,Abu Dhabi Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,26,122,,,,,,1,
2023,22,Abu Dhabi Grand Prix,Haas F1 Team,Kevin Magnussen,Nico Hülkenberg,31,161,20,15,0.0,0.0,0,0,0
2023,22,Abu Dhabi Grand Prix,Haas F1 Team,Nico Hülkenberg,Kevin Magnussen,36,202,15,20,0.0,0.0,1,1,1
2023,22,Abu Dhabi Grand Prix,McLaren,Lando Norris,Oscar Piastri,24,102,5,6,10.0,8.0,1,0,1
2023,22,Abu Dhabi Grand Prix,McLaren,Oscar Piastri,Lando Norris,22,21,6,5,8.0,10.0,0,1,1
2023,22,Abu Dhabi Grand Prix,Mercedes,George Russell,Lewis Hamilton,25,103,3,9,15.0,2.0,1,1,1
2023,22,Abu Dhabi Grand Prix,Mercedes,Lewis Hamilton,George Russell,38,331,9,3,2.0,15.0,0,0,0
2023,22,Abu Dhabi Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,26,184,1,4,26.0,12.0,1,1,1
2023,22,Abu Dhabi Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,33,256,4,1,12.0,26.0,0,0,0
2023,22,Abu Dhabi Grand Prix,Williams,Alexander Albon,Logan Sargeant,27,80,14,16,0.0,0.0,1,,1
2023,22,Abu Dhabi Grand Prix,Williams,Logan Sargeant,Alexander Albon,22,21,16,14,0.0,0.0,0,,0
2024,1,Bahrain Grand Prix,Alpine F1 Team,Esteban Ocon,Pierre Gasly,27,133,17,18,0.0,0.0,1,1,1
2024,1,Bahrain Grand Prix,Alpine F1 Team,Pierre Gasly,Esteban Ocon,28,130,18,17,0.0,0.0,0,0,1
2024,1,Bahrain Grand Prix,Aston Martin,Fernando Alonso,Lance Stroll,42,377,9,10,2.0,1.0,1,1,1
2024,1,Bahrain Grand Prix,Aston Martin,Lance Stroll,Fernando Alonso,25,143,10,9,1.0,2.0,0,0,1
2024,1,Bahrain Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,29,183,3,4,15.0,12.0,1,0,1
2024,1,Bahrain Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,26,123,4,3,12.0,15.0,0,1,1
2024,1,Bahrain Grand Prix,Haas F1 Team,Kevin Magnussen,Nico Hülkenberg,31,162,12,16,0.0,0.0,1,0,1
2024,1,Bahrain Grand Prix,Haas F1 Team,Nico Hülkenberg,Kevin Magnussen,36,203,16,12,0.0,0.0,0,1,0
2024,1,Bahrain Grand Prix,McLaren,Lando Norris,Oscar Piastri,24,103,6,8,8.0,4.0,1,1,1
2024,1,Bahrain Grand Prix,McLaren,Oscar Piastri,Lando Norris,22,22,8,6,4.0,8.0,0,0,0
2024,1,Bahrain Grand Prix,Mercedes,George Russell,Lewis Hamilton,26,104,5,7,10.0,6.0,1,1,1
2024,1,Bahrain Grand Prix,Mercedes,Lewis Hamilton,George Russell,39,332,7,5,6.0,10.0,0,0,0
2024,1,Bahrain Grand Prix,RB F1 Team,Daniel Ricciardo,Yuki Tsunoda,34,239,13,14,0.0,0.0,1,0,1
2024,1,Bahrain Grand Prix,RB F1 Team,Yuki Tsunoda,Daniel Ricciardo,23,64,14,13,0.0,0.0,0,1,1
2024,1,Bahrain Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,26,185,1,2,26.0,18.0,1,1,1
2024,1,Bahrain Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,34,257,2,1,18.0,26.0,0,0,1
2024,1,Bahrain Grand Prix,Sauber,Guanyu Zhou,Valtteri Bottas,24,44,11,19,0.0,0.0,1,0,1
2024,1,Bahrain Grand Prix,Sauber,Valtteri Bottas,Guanyu Zhou,34,222,19,11,0.0,0.0,0,1,0
2024,1,Bahrain Grand Prix,Williams,Alexander Albon,Logan Sargeant,27,81,15,20,0.0,0.0,1,1,1
2024,1,Bahrain Grand Prix,Williams,Logan Sargeant,Alexander Albon,23,22,20,15,0.0,0.0,0,0,0
2024,2,Saudi Arabian Grand Prix,Alpine F1 Team,Esteban Ocon,Pierre Gasly,27,134,,,,,,1,
2024,2,Saudi Arabian Grand Prix,Alpine F1 Team,Pierre Gasly,Esteban Ocon,28,131,,,,,,0,
2024,2,Saudi Arabian Grand Prix,Aston Martin,Fernando Alonso,Lance Stroll,42,378,,,,,,1,
2024,2,Saudi Arabian Grand Prix,Aston Martin,Lance Stroll,Fernando Alonso,25,144,,,,,,0,
2024,2,Saudi Arabian Grand Prix,Ferrari,Charles Leclerc,Oliver Bearman,26,124,3,7,16.0,6.0,1,1,1
2024,2,Saudi Arabian Grand Prix,Ferrari,Oliver Bearman,Charles Leclerc,18,0,7,3,6.0,16.0,0,0,0
2024,2,Saudi Arabian Grand Prix,Haas F1 Team,Kevin Magnussen,Nico Hülkenberg,31,163,12,10,0.0,1.0,0,1,0
2024,2,Saudi Arabian Grand Prix,Haas F1 Team,Nico Hülkenberg,Kevin Magnussen,36,204,10,12,1.0,0.0,1,0,1
2024,2,Saudi Arabian Grand Prix,McLaren,Lando Norris,Oscar Piastri,24,104,8,4,4.0,12.0,0,0,0
2024,2,Saudi Arabian Grand Prix,McLaren,Oscar Piastri,Lando Norris,22,23,4,8,12.0,4.0,1,1,1
2024,2,Saudi Arabian Grand Prix,Mercedes,George Russell,Lewis Hamilton,26,105,6,9,8.0,2.0,1,1,1
2024,2,Saudi Arabian Grand Prix,Mercedes,Lewis Hamilton,George Russell,39,333,9,6,2.0,8.0,0,0,0
2024,2,Saudi Arabian Grand Prix,RB F1 Team,Daniel Ricciardo,Yuki Tsunoda,34,240,16,15,0.0,0.0,0,0,1
2024,2,Saudi Arabian Grand Prix,RB F1 Team,Yuki Tsunoda,Daniel Ricciardo,23,65,15,16,0.0,0.0,1,1,1
2024,2,Saudi Arabian Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,26,186,1,2,25.0,18.0,1,1,1
2024,2,Saudi Arabian Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,34,258,2,1,18.0,25.0,0,0,1
2024,2,Saudi Arabian Grand Prix,Sauber,Guanyu Zhou,Valtteri Bottas,24,45,18,17,0.0,0.0,0,,1
2024,2,Saudi Arabian Grand Prix,Sauber,Valtteri Bottas,Guanyu Zhou,34,223,17,18,0.0,0.0,1,,1
2024,2,Saudi Arabian Grand Prix,Williams,Alexander Albon,Logan Sargeant,27,82,11,14,0.0,0.0,1,1,1
2024,2,Saudi Arabian Grand Prix,Williams,Logan Sargeant,Alexander Albon,23,23,14,11,0.0,0.0,0,0,0
2024,3,Australian Grand Prix,Alpine F1 Team,Esteban Ocon,Pierre Gasly,27,135,16,13,0.0,0.0,0,1,0
2024,3,Australian Grand Prix,Alpine F1 Team,Pierre Gasly,Esteban Ocon,28,132,13,16,0.0,0.0,1,0,1
2024,3,Australian Grand Prix,Aston Martin,Fernando Alonso,Lance Stroll,42,379,8,6,4.0,8.0,0,0,0
2024,3,Australian Grand Prix,Aston Martin,Lance Stroll,Fernando Alonso,25,145,6,8,8.0,4.0,1,1,1
2024,3,Australian Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,29,184,1,2,25.0,19.0,1,1,1
2024,3,Australian Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,26,125,2,1,19.0,25.0,0,0,1
2024,3,Australian Grand Prix,Haas F1 Team,Kevin Magnussen,Nico Hülkenberg,31,164,10,9,1.0,2.0,0,1,1
2024,3,Australian Grand Prix,Haas F1 Team,Nico Hülkenberg,Kevin Magnussen,36,205,9,10,2.0,1.0,1,0,1
2024,3,Australian Grand Prix,McLaren,Lando Norris,Oscar Piastri,24,105,3,4,15.0,12.0,1,1,1
2024,3,Australian Grand Prix,McLaren,Oscar Piastri,Lando Norris,22,24,4,3,12.0,15.0,0,0,1
2024,3,Australian Grand Prix,Mercedes,George Russell,Lewis Hamilton,26,106,,,,,,1,
2024,3,Australian Grand Prix,Mercedes,Lewis Hamilton,George Russell,39,334,,,,,,0,
2024,3,Australian Grand Prix,RB F1 Team,Daniel Ricciardo,Yuki Tsunoda,34,241,12,7,0.0,6.0,0,0,0
2024,3,Australian Grand Prix,RB F1 Team,Yuki Tsunoda,Daniel Ricciardo,23,66,7,12,6.0,0.0,1,1,1
2024,3,Australian Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,26,187,,,,,,1,
2024,3,Australian Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,34,259,,,,,,0,
2024,3,Australian Grand Prix,Sauber,Guanyu Zhou,Valtteri Bottas,24,46,15,14,0.0,0.0,0,0,1
2024,3,Australian Grand Prix,Sauber,Valtteri Bottas,Guanyu Zhou,34,224,14,15,0.0,0.0,1,1,1
2024,4,Japanese Grand Prix,Alpine F1 Team,Esteban Ocon,Pierre Gasly,27,136,15,16,0.0,0.0,1,1,1
2024,4,Japanese Grand Prix,Alpine F1 Team,Pierre Gasly,Esteban Ocon,28,133,16,15,0.0,0.0,0,0,1
2024,4,Japanese Grand Prix,Aston Martin,Fernando Alonso,Lance Stroll,42,380,6,12,8.0,0.0,1,1,1
2024,4,Japanese Grand Prix,Aston Martin,Lance Stroll,Fernando Alonso,25,146,12,6,0.0,8.0,0,0,0
2024,4,Japanese Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,29,185,3,4,15.0,12.0,1,1,1
2024,4,Japanese Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,26,126,4,3,12.0,15.0,0,0,1
2024,4,Japanese Grand Prix,Haas F1 Team,Kevin Magnussen,Nico Hülkenberg,31,165,13,11,0.0,0.0,0,0,0
2024,4,Japanese Grand Prix,Haas F1 Team,Nico Hülkenberg,Kevin Magnussen,36,206,11,13,0.0,0.0,1,1,1
2024,4,Japanese Grand Prix,McLaren,Lando Norris,Oscar Piastri,24,106,5,8,10.0,4.0,1,1,1
2024,4,Japanese Grand Prix,McLaren,Oscar Piastri,Lando Norris,23,25,8,5,4.0,10.0,0,0,0
2024,4,Japanese Grand Prix,Mercedes,George Russell,Lewis Hamilton,26,107,7,9,6.0,2.0,1,0,1
2024,4,Japanese Grand Prix,Mercedes,Lewis Hamilton,George Russell,39,335,9,7,2.0,6.0,0,1,0
2024,4,Japanese Grand Prix,RB F1 Team,Daniel Ricciardo,Yuki Tsunoda,34,242,,,,,,0,
2024,4,Japanese Grand Prix,RB F1 Team,Yuki Tsunoda,Daniel Ricciardo,23,67,,,,,,1,
2024,4,Japanese Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,26,188,1,2,26.0,18.0,1,1,1
2024,4,Japanese Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,34,260,2,1,18.0,26.0,0,0,1
2024,4,Japanese Grand Prix,Sauber,Guanyu Zhou,Valtteri Bottas,24,47,,,,,,0,
2024,4,Japanese Grand Prix,Sauber,Valtteri Bottas,Guanyu Zhou,34,225,,,,,,1,
2024,4,Japanese Grand Prix,Williams,Alexander Albon,Logan Sargeant,28,84,,,,,,1,
2024,4,Japanese Grand Prix,Williams,Logan Sargeant,Alexander Albon,23,24,,,,,,0,
2024,5,Chinese Grand Prix,Alpine F1 Team,Esteban Ocon,Pierre Gasly,27,137,11,13,0.0,0.0,1,1,1
2024,5,Chinese Grand Prix,Alpine F1 Team,Pierre Gasly,Esteban Ocon,28,134,13,11,0.0,0.0,0,0,0
2024,5,Chinese Grand Prix,Aston Martin,Fernando Alonso,Lance Stroll,42,381,7,15,7.0,0.0,1,1,1
2024,5,Chinese Grand Prix,Aston Martin,Lance Stroll,Fernando Alonso,25,147,15,7,0.0,7.0,0,0,0
2024,5,Chinese Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,29,186,5,4,10.0,12.0,0,0,1
2024,5,Chinese Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,26,127,4,5,12.0,10.0,1,1,1
2024,5,Chinese Grand Prix,Haas F1 Team,Kevin Magnussen,Nico Hülkenberg,31,166,16,10,0.0,1.0,0,0,0
2024,5,Chinese Grand Prix,Haas F1 Team,Nico Hülkenberg,Kevin Magnussen,36,207,10,16,1.0,0.0,1,1,1
2024,5,Chinese Grand Prix,McLaren,Lando Norris,Oscar Piastri,24,107,2,8,18.0,4.0,1,1,1
2024,5,Chinese Grand Prix,McLaren,Oscar Piastri,Lando Norris,23,26,8,2,4.0,18.0,0,0,0
2024,5,Chinese Grand Prix,Mercedes,George Russell,Lewis Hamilton,26,108,6,9,8.0,2.0,1,1,1
2024,5,Chinese Grand Prix,Mercedes,Lewis Hamilton,George Russell,39,336,9,6,2.0,8.0,0,0,0
2024,5,Chinese Grand Prix,RB F1 Team,Daniel Ricciardo,Yuki Tsunoda,34,243,,,,,,1,
2024,5,Chinese Grand Prix,RB F1 Team,Yuki Tsunoda,Daniel Ricciardo,23,68,,,,,,0,
2024,5,Chinese Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,26,189,1,3,25.0,15.0,1,1,1
2024,5,Chinese Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,34,261,3,1,15.0,25.0,0,0,0
2024,5,Chinese Grand Prix,Sauber,Guanyu Zhou,Valtteri Bottas,24,48,,,,,,0,
2024,5,Chinese Grand Prix,Sauber,Valtteri Bottas,Guanyu Zhou,34,226,,,,,,1,
2024,5,Chinese Grand Prix,Williams,Alexander Albon,Logan Sargeant,28,85,12,17,0.0,0.0,1,1,1
2024,5,Chinese Grand Prix,Williams,Logan Sargeant,Alexander Albon,23,25,17,12,0.0,0.0,0,0,0
2024,6,Miami Grand Prix,Alpine F1 Team,Esteban Ocon,Pierre Gasly,27,138,10,12,1.0,0.0,1,0,1
2024,6,Miami Grand Prix,Alpine F1 Team,Pierre Gasly,Esteban Ocon,28,135,12,10,0.0,1.0,0,1,0
2024,6,Miami Grand Prix,Aston Martin,Fernando Alonso,Lance Stroll,42,382,9,17,2.0,0.0,1,0,1
2024,6,Miami Grand Prix,Aston Martin,Lance Stroll,Fernando Alonso,25,148,17,9,0.0,2.0,0,1,0
2024,6,Miami Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,29,187,5,3,10.0,15.0,0,0,0
2024,6,Miami Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,26,128,3,5,15.0,10.0,1,1,1
2024,6,Miami Grand Prix,Haas F1 Team,Kevin Magnussen,Nico Hülkenberg,31,167,19,11,0.0,0.0,0,0,0
2024,6,Miami Grand Prix,Haas F1 Team,Nico Hülkenberg,Kevin Magnussen,36,208,11,19,0.0,0.0,1,1,1
2024,6,Miami Grand Prix,McLaren,Lando Norris,Oscar Piastri,24,108,1,13,25.0,0.0,1,1,1
2024,6,Miami Grand Prix,McLaren,Oscar Piastri,Lando Norris,23,27,13,1,0.0,25.0,0,0,0
2024,6,Miami Grand Prix,Mercedes,George Russell,Lewis Hamilton,26,109,8,6,4.0,8.0,0,1,0
2024,6,Miami Grand Prix,Mercedes,Lewis Hamilton,George Russell,39,337,6,8,8.0,4.0,1,0,1
2024,6,Miami Grand Prix,RB F1 Team,Daniel Ricciardo,Yuki Tsunoda,34,244,15,7,0.0,6.0,0,0,0
2024,6,Miami Grand Prix,RB F1 Team,Yuki Tsunoda,Daniel Ricciardo,23,69,7,15,6.0,0.0,1,1,1
2024,6,Miami Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,26,190,2,4,18.0,12.0,1,1,1
2024,6,Miami Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,34,262,4,2,12.0,18.0,0,0,0
2024,6,Miami Grand Prix,Sauber,Guanyu Zhou,Valtteri Bottas,24,49,14,16,0.0,0.0,1,0,1
2024,6,Miami Grand Prix,Sauber,Valtteri Bottas,Guanyu Zhou,34,227,16,14,0.0,0.0,0,1,0
2024,6,Miami Grand Prix,Williams,Alexander Albon,Logan Sargeant,28,86,,,,,,1,
2024,6,Miami Grand Prix,Williams,Logan Sargeant,Alexander Albon,23,26,,,,,,0,
2024,7,Emilia Romagna Grand Prix,Alpine F1 Team,Esteban Ocon,Pierre Gasly,27,139,14,16,0.0,0.0,1,1,1
2024,7,Emilia Romagna Grand Prix,Alpine F1 Team,Pierre Gasly,Esteban Ocon,28,136,16,14,0.0,0.0,0,0,0
2024,7,Emilia Romagna Grand Prix,Aston Martin,Fernando Alonso,Lance Stroll,42,383,19,9,0.0,2.0,0,0,0
2024,7,Emilia Romagna Grand Prix,Aston Martin,Lance Stroll,Fernando Alonso,25,149,9,19,2.0,0.0,1,1,1
2024,7,Emilia Romagna Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,29,188,5,3,10.0,15.0,0,0,0
2024,7,Emilia Romagna Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,26,129,3,5,15.0,10.0,1,1,1
2024,7,Emilia Romagna Grand Prix,Haas F1 Team,Kevin Magnussen,Nico Hülkenberg,31,168,12,11,0.0,0.0,0,0,1
2024,7,Emilia Romagna Grand Prix,Haas F1 Team,Nico Hülkenberg,Kevin Magnussen,36,209,11,12,0.0,0.0,1,1,1
2024,7,Emilia Romagna Grand Prix,McLaren,Lando Norris,Oscar Piastri,24,109,2,4,18.0,12.0,1,0,1
2024,7,Emilia Romagna Grand Prix,McLaren,Oscar Piastri,Lando Norris,23,28,4,2,12.0,18.0,0,1,0
2024,7,Emilia Romagna Grand Prix,Mercedes,George Russell,Lewis Hamilton,26,110,7,6,7.0,8.0,0,1,1
2024,7,Emilia Romagna Grand Prix,Mercedes,Lewis Hamilton,George Russell,39,338,6,7,8.0,7.0,1,0,1
2024,7,Emilia Romagna Grand Prix,RB F1 Team,Daniel Ricciardo,Yuki Tsunoda,34,245,13,10,0.0,1.0,0,0,0
2024,7,Emilia Romagna Grand Prix,RB F1 Team,Yuki Tsunoda,Daniel Ricciardo,24,70,10,13,1.0,0.0,1,1,1
2024,7,Emilia Romagna Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,26,191,1,8,25.0,4.0,1,1,1
2024,7,Emilia Romagna Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,34,263,8,1,4.0,25.0,0,0,0
2024,7,Emilia Romagna Grand Prix,Sauber,Guanyu Zhou,Valtteri Bottas,24,50,15,18,0.0,0.0,1,0,1
2024,7,Emilia Romagna Grand Prix,Sauber,Valtteri Bottas,Guanyu Zhou,34,228,18,15,0.0,0.0,0,1,0
2024,8,Monaco Grand Prix,Alpine F1 Team,Esteban Ocon,Pierre Gasly,27,140,,,,,,0,
2024,8,Monaco Grand Prix,Alpine F1 Team,Pierre Gasly,Esteban Ocon,28,137,,,,,,1,
2024,8,Monaco Grand Prix,Aston Martin,Fernando Alonso,Lance Stroll,42,384,11,14,0.0,0.0,1,0,1
2024,8,Monaco Grand Prix,Aston Martin,Lance Stroll,Fernando Alonso,25,150,14,11,0.0,0.0,0,1,0
2024,8,Monaco Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,29,189,3,1,15.0,25.0,0,0,0
2024,8,Monaco Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,26,130,1,3,25.0,15.0,1,1,1
2024,8,Monaco Grand Prix,Haas F1 Team,Kevin Magnussen,Nico Hülkenberg,31,169,,,,,,0,
2024,8,Monaco Grand Prix,Haas F1 Team,Nico Hülkenberg,Kevin Magnussen,36,210,,,,,,1,
2024,8,Monaco Grand Prix,McLaren,Lando Norris,Oscar Piastri,24,110,4,2,12.0,18.0,0,0,0
2024,8,Monaco Grand Prix,McLaren,Oscar Piastri,Lando Norris,23,29,2,4,18.0,12.0,1,1,1
2024,8,Monaco Grand Prix,Mercedes,George Russell,Lewis Hamilton,26,111,5,7,10.0,7.0,1,1,1
2024,8,Monaco Grand Prix,Mercedes,Lewis Hamilton,George Russell,39,339,7,5,7.0,10.0,0,0,0
2024,8,Monaco Grand Prix,RB F1 Team,Daniel Ricciardo,Yuki Tsunoda,34,246,12,8,0.0,4.0,0,0,0
2024,8,Monaco Grand Prix,RB F1 Team,Yuki Tsunoda,Daniel Ricciardo,24,71,8,12,4.0,0.0,1,1,1
2024,8,Monaco Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,26,192,,,,,,1,
2024,8,Monaco Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,34,264,,,,,,0,
2024,8,Monaco Grand Prix,Sauber,Guanyu Zhou,Valtteri Bottas,24,51,16,13,0.0,0.0,0,0,0
2024,8,Monaco Grand Prix,Sauber,Valtteri Bottas,Guanyu Zhou,34,229,13,16,0.0,0.0,1,1,1
2024,8,Monaco Grand Prix,Williams,Alexander Albon,Logan Sargeant,28,88,9,15,2.0,0.0,1,1,1
2024,8,Monaco Grand Prix,Williams,Logan Sargeant,Alexander Albon,23,28,15,9,0.0,2.0,0,0,0
2024,9,Canadian Grand Prix,Alpine F1 Team,Esteban Ocon,Pierre Gasly,27,141,10,9,1.0,2.0,0,0,1
2024,9,Canadian Grand Prix,Alpine F1 Team,Pierre Gasly,Esteban Ocon,28,138,9,10,2.0,1.0,1,1,1
2024,9,Canadian Grand Prix,Aston Martin,Fernando Alonso,Lance Stroll,42,385,6,7,8.0,6.0,1,1,1
2024,9,Canadian Grand Prix,Aston Martin,Lance Stroll,Fernando Alonso,25,151,7,6,6.0,8.0,0,0,1
2024,9,Canadian Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,29,190,,,,,,0,
2024,9,Canadian Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,26,131,,,,,,1,
2024,9,Canadian Grand Prix,Haas F1 Team,Kevin Magnussen,Nico Hülkenberg,31,170,12,11,0.0,0.0,0,1,1
2024,9,Canadian Grand Prix,Haas F1 Team,Nico Hülkenberg,Kevin Magnussen,36,211,11,12,0.0,0.0,1,0,1
2024,9,Canadian Grand Prix,McLaren,Lando Norris,Oscar Piastri,24,111,2,5,18.0,10.0,1,1,1
2024,9,Canadian Grand Prix,McLaren,Oscar Piastri,Lando Norris,23,30,5,2,10.0,18.0,0,0,0
2024,9,Canadian Grand Prix,Mercedes,George Russell,Lewis Hamilton,26,112,3,4,15.0,13.0,1,1,1
2024,9,Canadian Grand Prix,Mercedes,Lewis Hamilton,George Russell,39,340,4,3,13.0,15.0,0,0,1
2024,9,Canadian Grand Prix,RB F1 Team,Daniel Ricciardo,Yuki Tsunoda,34,247,8,14,4.0,0.0,1,1,1
2024,9,Canadian Grand Prix,RB F1 Team,Yuki Tsunoda,Daniel Ricciardo,24,72,14,8,0.0,4.0,0,0,0
2024,9,Canadian Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,26,193,,,,,,1,
2024,9,Canadian Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,34,265,,,,,,0,
2024,9,Canadian Grand Prix,Sauber,Guanyu Zhou,Valtteri Bottas,25,52,15,13,0.0,0.0,0,0,0
2024,9,Canadian Grand Prix,Sauber,Valtteri Bottas,Guanyu Zhou,34,230,13,15,0.0,0.0,1,1,1
2024,9,Canadian Grand Prix,Williams,Alexander Albon,Logan Sargeant,28,89,,,,,,1,
2024,9,Canadian Grand Prix,Williams,Logan Sargeant,Alexander Albon,23,29,,,,,,0,
2024,10,Spanish Grand Prix,Alpine F1 Team,Esteban Ocon,Pierre Gasly,27,142,10,9,1.0,2.0,0,0,1
2024,10,Spanish Grand Prix,Alpine F1 Team,Pierre Gasly,Esteban Ocon,28,139,9,10,2.0,1.0,1,1,1
2024,10,Spanish Grand Prix,Aston Martin,Fernando Alonso,Lance Stroll,42,386,12,14,0.0,0.0,1,1,1
2024,10,Spanish Grand Prix,Aston Martin,Lance Stroll,Fernando Alonso,25,152,14,12,0.0,0.0,0,0,0
2024,10,Spanish Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,29,191,6,5,8.0,10.0,0,0,1
2024,10,Spanish Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,26,132,5,6,10.0,8.0,1,1,1
2024,10,Spanish Grand Prix,Haas F1 Team,Kevin Magnussen,Nico Hülkenberg,31,171,17,11,0.0,0.0,0,0,0
2024,10,Spanish Grand Prix,Haas F1 Team,Nico Hülkenberg,Kevin Magnussen,36,212,11,17,0.0,0.0,1,1,1
2024,10,Spanish Grand Prix,McLaren,Lando Norris,Oscar Piastri,24,112,2,7,19.0,6.0,1,1,1
2024,10,Spanish Grand Prix,McLaren,Oscar Piastri,Lando Norris,23,31,7,2,6.0,19.0,0,0,0
2024,10,Spanish Grand Prix,Mercedes,George Russell,Lewis Hamilton,26,113,4,3,12.0,15.0,0,0,1
2024,10,Spanish Grand Prix,Mercedes,Lewis Hamilton,George Russell,39,341,3,4,15.0,12.0,1,1,1
2024,10,Spanish Grand Prix,RB F1 Team,Daniel Ricciardo,Yuki Tsunoda,34,248,15,19,0.0,0.0,1,0,1
2024,10,Spanish Grand Prix,RB F1 Team,Yuki Tsunoda,Daniel Ricciardo,24,73,19,15,0.0,0.0,0,1,0
2024,10,Spanish Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,26,194,1,8,25.0,4.0,1,1,1
2024,10,Spanish Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,34,266,8,1,4.0,25.0,0,0,0
2024,10,Spanish Grand Prix,Sauber,Guanyu Zhou,Valtteri Bottas,25,53,13,16,0.0,0.0,1,0,1
2024,10,Spanish Grand Prix,Sauber,Valtteri Bottas,Guanyu Zhou,34,231,16,13,0.0,0.0,0,1,0
2024,10,Spanish Grand Prix,Williams,Alexander Albon,Logan Sargeant,28,90,18,20,0.0,0.0,1,1,1
2024,10,Spanish Grand Prix,Williams,Logan Sargeant,Alexander Albon,23,30,20,18,0.0,0.0,0,0,0
2024,11,Austrian Grand Prix,Alpine F1 Team,Esteban Ocon,Pierre Gasly,27,143,12,10,0.0,1.0,0,1,0
2024,11,Austrian Grand Prix,Alpine F1 Team,Pierre Gasly,Esteban Ocon,28,140,10,12,1.0,0.0,1,0,1
2024,11,Austrian Grand Prix,Aston Martin,Fernando Alonso,Lance Stroll,42,387,18,13,0.0,0.0,0,1,0
2024,11,Austrian Grand Prix,Aston Martin,Lance Stroll,Fernando Alonso,25,153,13,18,0.0,0.0,1,0,1
2024,11,Austrian Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,29,192,3,11,15.0,0.0,1,1,1
2024,11,Austrian Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,26,133,11,3,0.0,15.0,0,0,0
2024,11,Austrian Grand Prix,Haas F1 Team,Kevin Magnussen,Nico Hülkenberg,31,172,8,6,4.0,8.0,0,0,0
2024,11,Austrian Grand Prix,Haas F1 Team,Nico Hülkenberg,Kevin Magnussen,36,213,6,8,8.0,4.0,1,1,1
2024,11,Austrian Grand Prix,McLaren,Lando Norris,Oscar Piastri,24,113,20,2,0.0,18.0,0,1,0
2024,11,Austrian Grand Prix,McLaren,Oscar Piastri,Lando Norris,23,32,2,20,18.0,0.0,1,0,1
2024,11,Austrian Grand Prix,Mercedes,George Russell,Lewis Hamilton,26,114,1,4,25.0,12.0,1,1,1
2024,11,Austrian Grand Prix,Mercedes,Lewis Hamilton,George Russell,39,342,4,1,12.0,25.0,0,0,0
2024,11,Austrian Grand Prix,RB F1 Team,Daniel Ricciardo,Yuki Tsunoda,34,249,9,14,2.0,0.0,1,1,1
2024,11,Austrian Grand Prix,RB F1 Team,Yuki Tsunoda,Daniel Ricciardo,24,74,14,9,0.0,2.0,0,0,0
2024,11,Austrian Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,26,195,5,7,10.0,6.0,1,1,1
2024,11,Austrian Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,34,267,7,5,6.0,10.0,0,0,0
2024,11,Austrian Grand Prix,Sauber,Guanyu Zhou,Valtteri Bottas,25,54,17,16,0.0,0.0,0,0,1
2024,11,Austrian Grand Prix,Sauber,Valtteri Bottas,Guanyu Zhou,34,232,16,17,0.0,0.0,1,1,1
2024,11,Austrian Grand Prix,Williams,Alexander Albon,Logan Sargeant,28,91,15,19,0.0,0.0,1,1,1
2024,11,Austrian Grand Prix,Williams,Logan Sargeant,Alexander Albon,23,31,19,15,0.0,0.0,0,0,0
2024,12,British Grand Prix,Alpine F1 Team,Esteban Ocon,Pierre Gasly,27,144,,,,,,1,
2024,12,British Grand Prix,Alpine F1 Team,Pierre Gasly,Esteban Ocon,28,141,,,,,,0,
2024,12,British Grand Prix,Aston Martin,Fernando Alonso,Lance Stroll,42,388,8,7,4.0,6.0,0,0,1
2024,12,British Grand Prix,Aston Martin,Lance Stroll,Fernando Alonso,25,154,7,8,6.0,4.0,1,1,1
2024,12,British Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,29,193,5,14,11.0,0.0,1,1,1
2024,12,British Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,26,134,14,5,0.0,11.0,0,0,0
2024,12,British Grand Prix,Haas F1 Team,Kevin Magnussen,Nico Hülkenberg,31,173,12,6,0.0,8.0,0,0,0
2024,12,British Grand Prix,Haas F1 Team,Nico Hülkenberg,Kevin Magnussen,36,214,6,12,8.0,0.0,1,1,1
2024,12,British Grand Prix,McLaren,Lando Norris,Oscar Piastri,24,114,3,4,15.0,12.0,1,1,1
2024,12,British Grand Prix,McLaren,Oscar Piastri,Lando Norris,23,33,4,3,12.0,15.0,0,0,1
2024,12,British Grand Prix,Mercedes,George Russell,Lewis Hamilton,26,115,,,,,,1,
2024,12,British Grand Prix,Mercedes,Lewis Hamilton,George Russell,39,343,,,,,,0,
2024,12,British Grand Prix,RB F1 Team,Daniel Ricciardo,Yuki Tsunoda,35,250,13,10,0.0,1.0,0,0,0
2024,12,British Grand Prix,RB F1 Team,Yuki Tsunoda,Daniel Ricciardo,24,75,10,13,1.0,0.0,1,1,1
2024,12,British Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,26,196,2,17,18.0,0.0,1,1,1
2024,12,British Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,34,268,17,2,0.0,18.0,0,0,0
2024,12,British Grand Prix,Sauber,Guanyu Zhou,Valtteri Bottas,25,55,18,15,0.0,0.0,0,1,0
2024,12,British Grand Prix,Sauber,Valtteri Bottas,Guanyu Zhou,34,233,15,18,0.0,0.0,1,0,1
2024,12,British Grand Prix,Williams,Alexander Albon,Logan Sargeant,28,92,9,11,2.0,0.0,1,1,1
2024,12,British Grand Prix,Williams,Logan Sargeant,Alexander Albon,23,32,11,9,0.0,2.0,0,0,0
2024,13,Hungarian Grand Prix,Alpine F1 Team,Esteban Ocon,Pierre Gasly,27,145,,,,,,1,
2024,13,Hungarian Grand Prix,Alpine F1 Team,Pierre Gasly,Esteban Ocon,28,141,,,,,,0,
2024,13,Hungarian Grand Prix,Aston Martin,Fernando Alonso,Lance Stroll,42,389,11,10,0.0,1.0,0,1,1
2024,13,Hungarian Grand Prix,Aston Martin,Lance Stroll,Fernando Alonso,25,155,10,11,1.0,0.0,1,0,1
2024,13,Hungarian Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,29,194,6,4,8.0,12.0,0,1,0
2024,13,Hungarian Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,26,135,4,6,12.0,8.0,1,0,1
2024,13,Hungarian Grand Prix,Haas F1 Team,Kevin Magnussen,Nico Hülkenberg,31,174,15,13,0.0,0.0,0,0,0
2024,13,Hungarian Grand Prix,Haas F1 Team,Nico Hülkenberg,Kevin Magnussen,36,215,13,15,0.0,0.0,1,1,1
2024,13,Hungarian Grand Prix,McLaren,Lando Norris,Oscar Piastri,24,115,2,1,18.0,25.0,0,1,1
2024,13,Hungarian Grand Prix,McLaren,Oscar Piastri,Lando Norris,23,34,1,2,25.0,18.0,1,0,1
2024,13,Hungarian Grand Prix,Mercedes,George Russell,Lewis Hamilton,26,116,8,3,5.0,15.0,0,0,0
2024,13,Hungarian Grand Prix,Mercedes,Lewis Hamilton,George Russell,39,344,3,8,15.0,5.0,1,1,1
2024,13,Hungarian Grand Prix,RB F1 Team,Daniel Ricciardo,Yuki Tsunoda,35,251,12,9,0.0,2.0,0,1,0
2024,13,Hungarian Grand Prix,RB F1 Team,Yuki Tsunoda,Daniel Ricciardo,24,76,9,12,2.0,0.0,1,0,1
2024,13,Hungarian Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,26,197,5,7,10.0,6.0,1,1,1
2024,13,Hungarian Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,34,269,7,5,6.0,10.0,0,0,0
2024,13,Hungarian Grand Prix,Sauber,Guanyu Zhou,Valtteri Bottas,25,56,19,16,0.0,0.0,0,0,0
2024,13,Hungarian Grand Prix,Sauber,Valtteri Bottas,Guanyu Zhou,34,234,16,19,0.0,0.0,1,1,1
2024,13,Hungarian Grand Prix,Williams,Alexander Albon,Logan Sargeant,28,93,14,17,0.0,0.0,1,1,1
2024,13,Hungarian Grand Prix,Williams,Logan Sargeant,Alexander Albon,23,33,17,14,0.0,0.0,0,0,0
2024,14,Belgian Grand Prix,Alpine F1 Team,Esteban Ocon,Pierre Gasly,27,146,9,13,2.0,0.0,1,1,1
2024,14,Belgian Grand Prix,Alpine F1 Team,Pierre Gasly,Esteban Ocon,28,142,13,9,0.0,2.0,0,0,0
2024,14,Belgian Grand Prix,Aston Martin,Fernando Alonso,Lance Stroll,42,390,8,11,4.0,0.0,1,1,1
2024,14,Belgian Grand Prix,Aston Martin,Lance Stroll,Fernando Alonso,25,156,11,8,0.0,4.0,0,0,0
2024,14,Belgian Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,29,195,6,3,8.0,15.0,0,0,0
2024,14,Belgian Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,26,136,3,6,15.0,8.0,1,1,1
2024,14,Belgian Grand Prix,Haas F1 Team,Kevin Magnussen,Nico Hülkenberg,31,175,14,18,0.0,0.0,1,0,1
2024,14,Belgian Grand Prix,Haas F1 Team,Nico Hülkenberg,Kevin Magnussen,36,216,18,14,0.0,0.0,0,1,0
2024,14,Belgian Grand Prix,McLaren,Lando Norris,Oscar Piastri,24,116,5,2,10.0,18.0,0,1,0
2024,14,Belgian Grand Prix,McLaren,Oscar Piastri,Lando Norris,23,35,2,5,18.0,10.0,1,0,1
2024,14,Belgian Grand Prix,Mercedes,George Russell,Lewis Hamilton,26,117,,,,,,0,
2024,14,Belgian Grand Prix,Mercedes,Lewis Hamilton,George Russell,39,345,,,,,,1,
2024,14,Belgian Grand Prix,RB F1 Team,Daniel Ricciardo,Yuki Tsunoda,35,252,10,16,1.0,0.0,1,1,1
2024,14,Belgian Grand Prix,RB F1 Team,Yuki Tsunoda,Daniel Ricciardo,24,77,16,10,0.0,1.0,0,0,0
2024,14,Belgian Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,26,198,4,7,12.0,7.0,1,1,1
2024,14,Belgian Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,34,270,7,4,7.0,12.0,0,0,0
2024,14,Belgian Grand Prix,Sauber,Guanyu Zhou,Valtteri Bottas,25,57,,,,,,0,
2024,14,Belgian Grand Prix,Sauber,Valtteri Bottas,Guanyu Zhou,34,235,,,,,,1,
2024,14,Belgian Grand Prix,Williams,Alexander Albon,Logan Sargeant,28,94,12,17,0.0,0.0,1,1,1
2024,14,Belgian Grand Prix,Williams,Logan Sargeant,Alexander Albon,23,34,17,12,0.0,0.0,0,0,0
2024,15,Dutch Grand Prix,Alpine F1 Team,Esteban Ocon,Pierre Gasly,27,147,15,9,0.0,2.0,0,0,0
2024,15,Dutch Grand Prix,Alpine F1 Team,Pierre Gasly,Esteban Ocon,28,143,9,15,2.0,0.0,1,1,1
2024,15,Dutch Grand Prix,Aston Martin,Fernando Alonso,Lance Stroll,43,391,10,13,1.0,0.0,1,1,1
2024,15,Dutch Grand Prix,Aston Martin,Lance Stroll,Fernando Alonso,25,157,13,10,0.0,1.0,0,0,0
2024,15,Dutch Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,29,196,5,3,10.0,15.0,0,0,0
2024,15,Dutch Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,26,137,3,5,15.0,10.0,1,1,1
2024,15,Dutch Grand Prix,Haas F1 Team,Kevin Magnussen,Nico Hülkenberg,31,176,18,11,0.0,0.0,0,0,0
2024,15,Dutch Grand Prix,Haas F1 Team,Nico Hülkenberg,Kevin Magnussen,37,217,11,18,0.0,0.0,1,1,1
2024,15,Dutch Grand Prix,McLaren,Lando Norris,Oscar Piastri,24,117,1,4,26.0,12.0,1,1,1
2024,15,Dutch Grand Prix,McLaren,Oscar Piastri,Lando Norris,23,36,4,1,12.0,26.0,0,0,0
2024,15,Dutch Grand Prix,Mercedes,George Russell,Lewis Hamilton,26,118,7,8,6.0,4.0,1,1,1
2024,15,Dutch Grand Prix,Mercedes,Lewis Hamilton,George Russell,39,346,8,7,4.0,6.0,0,0,1
2024,15,Dutch Grand Prix,RB F1 Team,Daniel Ricciardo,Yuki Tsunoda,35,253,12,17,0.0,0.0,1,0,1
2024,15,Dutch Grand Prix,RB F1 Team,Yuki Tsunoda,Daniel Ricciardo,24,78,17,12,0.0,0.0,0,1,0
2024,15,Dutch Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,26,199,2,6,18.0,8.0,1,1,1
2024,15,Dutch Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,34,271,6,2,8.0,18.0,0,0,0
2024,15,Dutch Grand Prix,Sauber,Guanyu Zhou,Valtteri Bottas,25,58,20,19,0.0,0.0,0,0,1
2024,15,Dutch Grand Prix,Sauber,Valtteri Bottas,Guanyu Zhou,34,236,19,20,0.0,0.0,1,1,1
2024,15,Dutch Grand Prix,Williams,Alexander Albon,Logan Sargeant,28,95,14,16,0.0,0.0,1,,1
2024,15,Dutch Grand Prix,Williams,Logan Sargeant,Alexander Albon,23,35,16,14,0.0,0.0,0,,0
2024,16,Italian Grand Prix,Alpine F1 Team,Esteban Ocon,Pierre Gasly,27,148,14,15,0.0,0.0,1,0,1
2024,16,Italian Grand Prix,Alpine F1 Team,Pierre Gasly,Esteban Ocon,28,144,15,14,0.0,0.0,0,1,1
2024,16,Italian Grand Prix,Aston Martin,Fernando Alonso,Lance Stroll,43,392,11,19,0.0,0.0,1,1,1
2024,16,Italian Grand Prix,Aston Martin,Lance Stroll,Fernando Alonso,25,158,19,11,0.0,0.0,0,0,0
2024,16,Italian Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,30,197,4,1,12.0,25.0,0,0,0
2024,16,Italian Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,26,138,1,4,25.0,12.0,1,1,1
2024,16,Italian Grand Prix,Haas F1 Team,Kevin Magnussen,Nico Hülkenberg,31,177,10,17,1.0,0.0,1,0,1
2024,16,Italian Grand Prix,Haas F1 Team,Nico Hülkenberg,Kevin Magnussen,37,218,17,10,0.0,1.0,0,1,0
2024,16,Italian Grand Prix,McLaren,Lando Norris,Oscar Piastri,24,118,3,2,16.0,18.0,0,1,1
2024,16,Italian Grand Prix,McLaren,Oscar Piastri,Lando Norris,23,37,2,3,18.0,16.0,1,0,1
2024,16,Italian Grand Prix,Mercedes,George Russell,Lewis Hamilton,26,119,7,5,6.0,10.0,0,1,0
2024,16,Italian Grand Prix,Mercedes,Lewis Hamilton,George Russell,39,347,5,7,10.0,6.0,1,0,1
2024,16,Italian Grand Prix,RB F1 Team,Daniel Ricciardo,Yuki Tsunoda,35,254,,,,,,1,
2024,16,Italian Grand Prix,RB F1 Team,Yuki Tsunoda,Daniel Ricciardo,24,79,,,,,,0,
2024,16,Italian Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,26,200,6,8,8.0,4.0,1,1,1
2024,16,Italian Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,34,272,8,6,4.0,8.0,0,0,0
2024,16,Italian Grand Prix,Sauber,Guanyu Zhou,Valtteri Bottas,25,59,18,16,0.0,0.0,0,0,0
2024,16,Italian Grand Prix,Sauber,Valtteri Bottas,Guanyu Zhou,35,237,16,18,0.0,0.0,1,1,1
2024,16,Italian Grand Prix,Williams,Alexander Albon,Franco Colapinto,28,96,9,12,2.0,0.0,1,1,1
2024,16,Italian Grand Prix,Williams,Franco Colapinto,Alexander Albon,21,0,12,9,0.0,2.0,0,0,0
2024,17,Azerbaijan Grand Prix,Alpine F1 Team,Esteban Ocon,Pierre Gasly,27,149,15,12,0.0,0.0,0,,0
2024,17,Azerbaijan Grand Prix,Alpine F1 Team,Pierre Gasly,Esteban Ocon,28,145,12,15,0.0,0.0,1,,1
2024,17,Azerbaijan Grand Prix,Aston Martin,Fernando Alonso,Lance Stroll,43,393,,,,,,1,
2024,17,Azerbaijan Grand Prix,Aston Martin,Lance Stroll,Fernando Alonso,25,159,,,,,,0,
2024,17,Azerbaijan Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,30,198,,,,,,0,
2024,17,Azerbaijan Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,26,139,,,,,,1,
2024,17,Azerbaijan Grand Prix,Haas F1 Team,Nico Hülkenberg,Oliver Bearman,37,219,11,10,0.0,1.0,0,0,1
2024,17,Azerbaijan Grand Prix,Haas F1 Team,Oliver Bearman,Nico Hülkenberg,19,1,10,11,1.0,0.0,1,1,1
2024,17,Azerbaijan Grand Prix,McLaren,Lando Norris,Oscar Piastri,24,119,4,1,13.0,25.0,0,0,0
2024,17,Azerbaijan Grand Prix,McLaren,Oscar Piastri,Lando Norris,23,38,1,4,25.0,13.0,1,1,1
2024,17,Azerbaijan Grand Prix,Mercedes,George Russell,Lewis Hamilton,26,120,3,9,15.0,2.0,1,1,1
2024,17,Azerbaijan Grand Prix,Mercedes,Lewis Hamilton,George Russell,39,348,9,3,2.0,15.0,0,0,0
2024,17,Azerbaijan Grand Prix,RB F1 Team,Daniel Ricciardo,Yuki Tsunoda,35,255,,,,,,0,
2024,17,Azerbaijan Grand Prix,RB F1 Team,Yuki Tsunoda,Daniel Ricciardo,24,80,,,,,,1,
2024,17,Azerbaijan Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,26,201,,,,,,0,
2024,17,Azerbaijan Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,34,273,,,,,,1,
2024,17,Azerbaijan Grand Prix,Sauber,Guanyu Zhou,Valtteri Bottas,25,60,14,16,0.0,0.0,1,0,1
2024,17,Azerbaijan Grand Prix,Sauber,Valtteri Bottas,Guanyu Zhou,35,238,16,14,0.0,0.0,0,1,0
2024,17,Azerbaijan Grand Prix,Williams,Alexander Albon,Franco Colapinto,28,97,7,8,6.0,4.0,1,0,1
2024,17,Azerbaijan Grand Prix,Williams,Franco Colapinto,Alexander Albon,21,1,8,7,4.0,6.0,0,1,1
2024,18,Singapore Grand Prix,Alpine F1 Team,Esteban Ocon,Pierre Gasly,28,150,13,17,0.0,0.0,1,1,1
2024,18,Singapore Grand Prix,Alpine F1 Team,Pierre Gasly,Esteban Ocon,28,146,17,13,0.0,0.0,0,0,0
2024,18,Singapore Grand Prix,Aston Martin,Fernando Alonso,Lance Stroll,43,394,8,14,4.0,0.0,1,1,1
2024,18,Singapore Grand Prix,Aston Martin,Lance Stroll,Fernando Alonso,25,160,14,8,0.0,4.0,0,0,0
2024,18,Singapore Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,30,199,7,5,6.0,10.0,0,0,0
2024,18,Singapore Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,26,140,5,7,10.0,6.0,1,1,1
2024,18,Singapore Grand Prix,Haas F1 Team,Kevin Magnussen,Nico Hülkenberg,31,178,,,,,,0,
2024,18,Singapore Grand Prix,Haas F1 Team,Nico Hülkenberg,Kevin Magnussen,37,220,,,,,,1,
2024,18,Singapore Grand Prix,McLaren,Lando Norris,Oscar Piastri,24,120,1,3,25.0,15.0,1,1,1
2024,18,Singapore Grand Prix,McLaren,Oscar Piastri,Lando Norris,23,39,3,1,15.0,25.0,0,0,0
2024,18,Singapore Grand Prix,Mercedes,George Russell,Lewis Hamilton,26,121,4,6,12.0,8.0,1,0,1
2024,18,Singapore Grand Prix,Mercedes,Lewis Hamilton,George Russell,39,349,6,4,8.0,12.0,0,1,0
2024,18,Singapore Grand Prix,RB F1 Team,Daniel Ricciardo,Yuki Tsunoda,35,256,18,12,0.0,0.0,0,0,0
2024,18,Singapore Grand Prix,RB F1 Team,Yuki Tsunoda,Daniel Ricciardo,24,81,12,18,0.0,0.0,1,1,1
2024,18,Singapore Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,26,202,2,10,18.0,1.0,1,1,1
2024,18,Singapore Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,34,274,10,2,1.0,18.0,0,0,0
2024,18,Singapore Grand Prix,Sauber,Guanyu Zhou,Valtteri Bottas,25,61,15,16,0.0,0.0,1,0,1
2024,18,Singapore Grand Prix,Sauber,Valtteri Bottas,Guanyu Zhou,35,239,16,15,0.0,0.0,0,1,1
2024,18,Singapore Grand Prix,Williams,Alexander Albon,Franco Colapinto,28,98,,,,,,1,
2024,18,Singapore Grand Prix,Williams,Franco Colapinto,Alexander Albon,21,2,,,,,,0,
2024,19,United States Grand Prix,Alpine F1 Team,Esteban Ocon,Pierre Gasly,28,151,18,12,0.0,0.0,0,0,0
2024,19,United States Grand Prix,Alpine F1 Team,Pierre Gasly,Esteban Ocon,28,147,12,18,0.0,0.0,1,1,1
2024,19,United States Grand Prix,Aston Martin,Fernando Alonso,Lance Stroll,43,395,13,15,0.0,0.0,1,1,1
2024,19,United States Grand Prix,Aston Martin,Lance Stroll,Fernando Alonso,25,161,15,13,0.0,0.0,0,0,0
2024,19,United States Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,30,200,2,1,18.0,25.0,0,1,1
2024,19,United States Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,27,141,1,2,25.0,18.0,1,0,1
2024,19,United States Grand Prix,Haas F1 Team,Kevin Magnussen,Nico Hülkenberg,32,179,11,8,0.0,4.0,0,1,0
2024,19,United States Grand Prix,Haas F1 Team,Nico Hülkenberg,Kevin Magnussen,37,221,8,11,4.0,0.0,1,0,1
2024,19,United States Grand Prix,McLaren,Lando Norris,Oscar Piastri,24,121,4,5,12.0,10.0,1,1,1
2024,19,United States Grand Prix,McLaren,Oscar Piastri,Lando Norris,23,40,5,4,10.0,12.0,0,0,1
2024,19,United States Grand Prix,Mercedes,George Russell,Lewis Hamilton,26,122,,,,,,1,
2024,19,United States Grand Prix,Mercedes,Lewis Hamilton,George Russell,39,350,,,,,,0,
2024,19,United States Grand Prix,RB F1 Team,Liam Lawson,Yuki Tsunoda,22,5,9,14,2.0,0.0,1,0,1
2024,19,United States Grand Prix,RB F1 Team,Yuki Tsunoda,Liam Lawson,24,82,14,9,0.0,2.0,0,1,0
2024,19,United States Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,27,203,3,7,15.0,6.0,1,1,1
2024,19,United States Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,34,275,7,3,6.0,15.0,0,0,0
2024,19,United States Grand Prix,Sauber,Guanyu Zhou,Valtteri Bottas,25,62,19,17,0.0,0.0,0,0,0
2024,19,United States Grand Prix,Sauber,Valtteri Bottas,Guanyu Zhou,35,240,17,19,0.0,0.0,1,1,1
2024,19,United States Grand Prix,Williams,Alexander Albon,Franco Colapinto,28,99,16,10,0.0,1.0,0,1,0
2024,19,United States Grand Prix,Williams,Franco Colapinto,Alexander Albon,21,3,10,16,1.0,0.0,1,0,1
2024,20,Mexico City Grand Prix,Alpine F1 Team,Esteban Ocon,Pierre Gasly,28,152,13,10,0.0,1.0,0,0,0
2024,20,Mexico City Grand Prix,Alpine F1 Team,Pierre Gasly,Esteban Ocon,28,148,10,13,1.0,0.0,1,1,1
2024,20,Mexico City Grand Prix,Aston Martin,Fernando Alonso,Lance Stroll,43,396,,,,,,1,
2024,20,Mexico City Grand Prix,Aston Martin,Lance Stroll,Fernando Alonso,25,162,,,,,,0,
2024,20,Mexico City Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,30,201,1,3,25.0,16.0,1,1,1
2024,20,Mexico City Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,27,142,3,1,16.0,25.0,0,0,0
2024,20,Mexico City Grand Prix,Haas F1 Team,Kevin Magnussen,Nico Hülkenberg,32,180,7,9,6.0,2.0,1,1,1
2024,20,Mexico City Grand Prix,Haas F1 Team,Nico Hülkenberg,Kevin Magnussen,37,222,9,7,2.0,6.0,0,0,0
2024,20,Mexico City Grand Prix,McLaren,Lando Norris,Oscar Piastri,24,122,2,8,18.0,4.0,1,1,1
2024,20,Mexico City Grand Prix,McLaren,Oscar Piastri,Lando Norris,23,41,8,2,4.0,18.0,0,0,0
2024,20,Mexico City Grand Prix,Mercedes,George Russell,Lewis Hamilton,26,123,5,4,10.0,12.0,0,1,1
2024,20,Mexico City Grand Prix,Mercedes,Lewis Hamilton,George Russell,39,351,4,5,12.0,10.0,1,0,1
2024,20,Mexico City Grand Prix,RB F1 Team,Liam Lawson,Yuki Tsunoda,22,6,,,,,,0,
2024,20,Mexico City Grand Prix,RB F1 Team,Yuki Tsunoda,Liam Lawson,24,83,,,,,,1,
2024,20,Mexico City Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,27,204,6,17,8.0,0.0,1,1,1
2024,20,Mexico City Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,34,276,17,6,0.0,8.0,0,0,0
2024,20,Mexico City Grand Prix,Sauber,Guanyu Zhou,Valtteri Bottas,25,63,15,14,0.0,0.0,0,0,1
2024,20,Mexico City Grand Prix,Sauber,Valtteri Bottas,Guanyu Zhou,35,241,14,15,0.0,0.0,1,1,1
2024,20,Mexico City Grand Prix,Williams,Alexander Albon,Franco Colapinto,28,100,,,,,,1,
2024,20,Mexico City Grand Prix,Williams,Franco Colapinto,Alexander Albon,21,4,,,,,,0,
2024,21,São Paulo Grand Prix,Alpine F1 Team,Esteban Ocon,Pierre Gasly,28,153,2,3,18.0,15.0,1,1,1
2024,21,São Paulo Grand Prix,Alpine F1 Team,Pierre Gasly,Esteban Ocon,28,149,3,2,15.0,18.0,0,0,1
2024,21,São Paulo Grand Prix,Aston Martin,Fernando Alonso,Lance Stroll,43,397,,,,,,1,
2024,21,São Paulo Grand Prix,Aston Martin,Lance Stroll,Fernando Alonso,26,163,,,,,,0,
2024,21,São Paulo Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,30,202,,,,,,0,
2024,21,São Paulo Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,27,143,,,,,,1,
2024,21,São Paulo Grand Prix,Haas F1 Team,Nico Hülkenberg,Oliver Bearman,37,223,,,,,,0,
2024,21,São Paulo Grand Prix,Haas F1 Team,Oliver Bearman,Nico Hülkenberg,19,2,,,,,,1,
2024,21,São Paulo Grand Prix,McLaren,Lando Norris,Oscar Piastri,24,123,6,8,8.0,4.0,1,1,1
2024,21,São Paulo Grand Prix,McLaren,Oscar Piastri,Lando Norris,23,42,8,6,4.0,8.0,0,0,0
2024,21,São Paulo Grand Prix,Mercedes,George Russell,Lewis Hamilton,26,124,4,10,12.0,1.0,1,1,1
2024,21,São Paulo Grand Prix,Mercedes,Lewis Hamilton,George Russell,39,352,10,4,1.0,12.0,0,0,0
2024,21,São Paulo Grand Prix,RB F1 Team,Liam Lawson,Yuki Tsunoda,22,7,9,7,2.0,6.0,0,0,0
2024,21,São Paulo Grand Prix,RB F1 Team,Yuki Tsunoda,Liam Lawson,24,84,7,9,6.0,2.0,1,1,1
2024,21,São Paulo Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,27,205,1,11,26.0,0.0,1,1,1
2024,21,São Paulo Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,34,277,11,1,0.0,26.0,0,0,0
2024,21,São Paulo Grand Prix,Sauber,Guanyu Zhou,Valtteri Bottas,25,64,15,13,0.0,0.0,0,0,0
2024,21,São Paulo Grand Prix,Sauber,Valtteri Bottas,Guanyu Zhou,35,242,13,15,0.0,0.0,1,1,1
2024,21,São Paulo Grand Prix,Williams,Alexander Albon,Franco Colapinto,28,101,,,,,,1,
2024,21,São Paulo Grand Prix,Williams,Franco Colapinto,Alexander Albon,21,5,,,,,,0,
2024,22,Las Vegas Grand Prix,Alpine F1 Team,Esteban Ocon,Pierre Gasly,28,154,,,,,,0,
2024,22,Las Vegas Grand Prix,Alpine F1 Team,Pierre Gasly,Esteban Ocon,28,150,,,,,,1,
2024,22,Las Vegas Grand Prix,Aston Martin,Fernando Alonso,Lance Stroll,43,398,11,15,0.0,0.0,1,1,1
2024,22,Las Vegas Grand Prix,Aston Martin,Lance Stroll,Fernando Alonso,26,163,15,11,0.0,0.0,0,0,0
2024,22,Las Vegas Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,30,203,3,4,15.0,12.0,1,1,1
2024,22,Las Vegas Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,27,144,4,3,12.0,15.0,0,0,1
2024,22,Las Vegas Grand Prix,Haas F1 Team,Kevin Magnussen,Nico Hülkenberg,32,181,12,8,0.0,4.0,0,0,0
2024,22,Las Vegas Grand Prix,Haas F1 Team,Nico Hülkenberg,Kevin Magnussen,37,224,8,12,4.0,0.0,1,1,1
2024,22,Las Vegas Grand Prix,McLaren,Lando Norris,Oscar Piastri,25,124,6,7,9.0,6.0,1,1,1
2024,22,Las Vegas Grand Prix,McLaren,Oscar Piastri,Lando Norris,23,43,7,6,6.0,9.0,0,0,1
2024,22,Las Vegas Grand Prix,Mercedes,George Russell,Lewis Hamilton,26,125,1,2,25.0,18.0,1,1,1
2024,22,Las Vegas Grand Prix,Mercedes,Lewis Hamilton,George Russell,39,353,2,1,18.0,25.0,0,0,1
2024,22,Las Vegas Grand Prix,RB F1 Team,Liam Lawson,Yuki Tsunoda,22,8,16,9,0.0,2.0,0,0,0
2024,22,Las Vegas Grand Prix,RB F1 Team,Yuki Tsunoda,Liam Lawson,24,85,9,16,2.0,0.0,1,1,1
2024,22,Las Vegas Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,27,206,5,10,10.0,1.0,1,1,1
2024,22,Las Vegas Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,34,278,10,5,1.0,10.0,0,0,0
2024,22,Las Vegas Grand Prix,Sauber,Guanyu Zhou,Valtteri Bottas,25,65,13,18,0.0,0.0,1,1,1
2024,22,Las Vegas Grand Prix,Sauber,Valtteri Bottas,Guanyu Zhou,35,243,18,13,0.0,0.0,0,0,0
2024,22,Las Vegas Grand Prix,Williams,Alexander Albon,Franco Colapinto,28,101,,,,,,0,
2024,22,Las Vegas Grand Prix,Williams,Franco Colapinto,Alexander Albon,21,6,,,,,,1,
2024,23,Qatar Grand Prix,Alpine F1 Team,Esteban Ocon,Pierre Gasly,28,155,,,,,,0,
2024,23,Qatar Grand Prix,Alpine F1 Team,Pierre Gasly,Esteban Ocon,28,151,,,,,,1,
2024,23,Qatar Grand Prix,Aston Martin,Fernando Alonso,Lance Stroll,43,399,,,,,,1,
2024,23,Qatar Grand Prix,Aston Martin,Lance Stroll,Fernando Alonso,26,164,,,,,,0,
2024,23,Qatar Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,30,204,6,2,8.0,18.0,0,0,0
2024,23,Qatar Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,27,145,2,6,18.0,8.0,1,1,1
2024,23,Qatar Grand Prix,Haas F1 Team,Kevin Magnussen,Nico Hülkenberg,32,182,,,,,,1,
2024,23,Qatar Grand Prix,Haas F1 Team,Nico Hülkenberg,Kevin Magnussen,37,225,,,,,,0,
2024,23,Qatar Grand Prix,McLaren,Lando Norris,Oscar Piastri,25,125,10,3,2.0,15.0,0,1,0
2024,23,Qatar Grand Prix,McLaren,Oscar Piastri,Lando Norris,23,44,3,10,15.0,2.0,1,0,1
2024,23,Qatar Grand Prix,Mercedes,George Russell,Lewis Hamilton,26,126,4,12,12.0,0.0,1,1,1
2024,23,Qatar Grand Prix,Mercedes,Lewis Hamilton,George Russell,39,354,12,4,0.0,12.0,0,0,0
2024,23,Qatar Grand Prix,RB F1 Team,Liam Lawson,Yuki Tsunoda,22,9,14,13,0.0,0.0,0,0,1
2024,23,Qatar Grand Prix,RB F1 Team,Yuki Tsunoda,Liam Lawson,24,86,13,14,0.0,0.0,1,1,1
2024,23,Qatar Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,27,207,,,,,,1,
2024,23,Qatar Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,34,279,,,,,,0,
2024,23,Qatar Grand Prix,Sauber,Guanyu Zhou,Valtteri Bottas,25,66,8,11,4.0,0.0,1,1,1
2024,23,Qatar Grand Prix,Sauber,Valtteri Bottas,Guanyu Zhou,35,244,11,8,0.0,4.0,0,0,0
2024,23,Qatar Grand Prix,Williams,Alexander Albon,Franco Colapinto,28,102,,,,,,1,
2024,23,Qatar Grand Prix,Williams,Franco Colapinto,Alexander Albon,21,7,,,,,,0,
2024,24,Abu Dhabi Grand Prix,Alpine F1 Team,Jack Doohan,Pierre Gasly,21,0,15,7,0.0,6.0,0,0,0
2024,24,Abu Dhabi Grand Prix,Alpine F1 Team,Pierre Gasly,Jack Doohan,28,152,7,15,6.0,0.0,1,1,1
2024,24,Abu Dhabi Grand Prix,Aston Martin,Fernando Alonso,Lance Stroll,43,400,9,14,2.0,0.0,1,1,1
2024,24,Abu Dhabi Grand Prix,Aston Martin,Lance Stroll,Fernando Alonso,26,165,14,9,0.0,2.0,0,0,0
2024,24,Abu Dhabi Grand Prix,Ferrari,Carlos Sainz,Charles Leclerc,30,205,2,3,18.0,15.0,1,1,1
2024,24,Abu Dhabi Grand Prix,Ferrari,Charles Leclerc,Carlos Sainz,27,146,3,2,15.0,18.0,0,0,1
2024,24,Abu Dhabi Grand Prix,Haas F1 Team,Kevin Magnussen,Nico Hülkenberg,32,183,16,8,0.0,4.0,0,0,0
2024,24,Abu Dhabi Grand Prix,Haas F1 Team,Nico Hülkenberg,Kevin Magnussen,37,226,8,16,4.0,0.0,1,1,1
2024,24,Abu Dhabi Grand Prix,McLaren,Lando Norris,Oscar Piastri,25,126,1,10,25.0,1.0,1,1,1
2024,24,Abu Dhabi Grand Prix,McLaren,Oscar Piastri,Lando Norris,23,45,10,1,1.0,25.0,0,0,0
2024,24,Abu Dhabi Grand Prix,Mercedes,George Russell,Lewis Hamilton,26,127,5,4,10.0,12.0,0,1,1
2024,24,Abu Dhabi Grand Prix,Mercedes,Lewis Hamilton,George Russell,39,355,4,5,12.0,10.0,1,0,1
2024,24,Abu Dhabi Grand Prix,RB F1 Team,Liam Lawson,Yuki Tsunoda,22,10,,,,,,0,
2024,24,Abu Dhabi Grand Prix,RB F1 Team,Yuki Tsunoda,Liam Lawson,24,87,,,,,,1,
2024,24,Abu Dhabi Grand Prix,Red Bull,Max Verstappen,Sergio Pérez,27,208,,,,,,1,
2024,24,Abu Dhabi Grand Prix,Red Bull,Sergio Pérez,Max Verstappen,34,280,,,,,,0,
2024,24,Abu Dhabi Grand Prix,Sauber,Guanyu Zhou,Valtteri Bottas,25,67,,,,,,0,
2024,24,Abu Dhabi Grand Prix,Sauber,Valtteri Bottas,Guanyu Zhou,35,245,,,,,,1,
2024,24,Abu Dhabi Grand Prix,Williams,Alexander Albon,Franco Colapinto,28,103,,,,,,1,
2024,24,Abu Dhabi Grand Prix,Williams,Franco Colapinto,Alexander Albon,21,8,,,,,,0,
2025,1,Australian Grand Prix,Alpine F1 Team,Jack Doohan,Pierre Gasly,22,1,,,,,,0,
2025,1,Australian Grand Prix,Alpine F1 Team,Pierre Gasly,Jack Doohan,29,153,,,,,,1,
2025,1,Australian Grand Prix,Aston Martin,Fernando Alonso,Lance Stroll,43,401,,,,,,1,
2025,1,Australian Grand Prix,Aston Martin,Lance Stroll,Fernando Alonso,26,166,,,,,,0,
2025,1,Australian Grand Prix,Ferrari,Charles Leclerc,Lewis Hamilton,27,147,8,10,4.0,1.0,1,1,1
2025,1,Australian Grand Prix,Ferrari,Lewis Hamilton,Charles Leclerc,40,356,10,8,1.0,4.0,0,0,0
2025,1,Australian Grand Prix,Haas F1 Team,Esteban Ocon,Oliver Bearman,28,156,13,14,0.0,0.0,1,,1
2025,1,Australian Grand Prix,Haas F1 Team,Oliver Bearman,Esteban Ocon,19,3,14,13,0.0,0.0,0,,1
2025,1,Australian Grand Prix,McLaren,Lando Norris,Oscar Piastri,25,127,1,9,25.0,2.0,1,1,1
2025,1,Australian Grand Prix,McLaren,Oscar Piastri,Lando Norris,23,46,9,1,2.0,25.0,0,0,0
2025,1,Australian Grand Prix,Mercedes,Andrea Kimi Antonelli,George Russell,18,0,4,3,12.0,15.0,0,0,1
2025,1,Australian Grand Prix,Mercedes,George Russell,Andrea Kimi Antonelli,27,128,3,4,15.0,12.0,1,1,1
2025,1,Australian Grand Prix,RB F1 Team,Isack Hadjar,Yuki Tsunoda,20,0,,,,,,0,
2025,1,Australian Grand Prix,RB F1 Team,Yuki Tsunoda,Isack Hadjar,24,88,,,,,,1,
2025,1,Australian Grand Prix,Red Bull,Liam Lawson,Max Verstappen,23,11,,,,,,0,
2025,1,Australian Grand Prix,Red Bull,Max Verstappen,Liam Lawson,27,209,,,,,,1,
2025,1,Australian Grand Prix,Sauber,Gabriel Bortoleto,Nico Hülkenberg,20,0,,,,,,1,
2025,1,Australian Grand Prix,Sauber,Nico Hülkenberg,Gabriel Bortoleto,37,227,,,,,,0,
2025,1,Australian Grand Prix,Williams,Alexander Albon,Carlos Sainz,28,104,,,,,,1,
2025,1,Australian Grand Prix,Williams,Carlos Sainz,Alexander Albon,30,206,,,,,,0,
2025,2,Chinese Grand Prix,Alpine F1 Team,Jack Doohan,Pierre Gasly,22,2,,,,,,0,
2025,2,Chinese Grand Prix,Alpine F1 Team,Pierre Gasly,Jack Doohan,29,154,,,,,,1,
2025,2,Chinese Grand Prix,Aston Martin,Fernando Alonso,Lance Stroll,43,402,,,,,,1,
2025,2,Chinese Grand Prix,Aston Martin,Lance Stroll,Fernando Alonso,26,167,,,,,,0,
2025,2,Chinese Grand Prix,Ferrari,Charles Leclerc,Lewis Hamilton,27,148,,,,,,0,
2025,2,Chinese Grand Prix,Ferrari,Lewis Hamilton,Charles Leclerc,40,357,,,,,,1,
2025,2,Chinese Grand Prix,Haas F1 Team,Esteban Ocon,Oliver Bearman,28,157,5,8,10.0,4.0,1,1,1
2025,2,Chinese Grand Prix,Haas F1 Team,Oliver Bearman,Esteban Ocon,19,4,8,5,4.0,10.0,0,0,0
2025,2,Chinese Grand Prix,McLaren,Lando Norris,Oscar Piastri,25,128,2,1,18.0,25.0,0,0,1
2025,2,Chinese Grand Prix,McLaren,Oscar Piastri,Lando Norris,23,47,1,2,25.0,18.0,1,1,1
2025,2,Chinese Grand Prix,Mercedes,Andrea Kimi Antonelli,George Russell,18,1,6,3,8.0,15.0,0,0,0
2025,2,Chinese Grand Prix,Mercedes,George Russell,Andrea Kimi Antonelli,27,129,3,6,15.0,8.0,1,1,1
2025,2,Chinese Grand Prix,RB F1 Team,Isack Hadjar,Yuki Tsunoda,20,1,11,16,0.0,0.0,1,1,1
2025,2,Chinese Grand Prix,RB F1 Team,Yuki Tsunoda,Isack Hadjar,24,89,16,11,0.0,0.0,0,0,0
2025,2,Chinese Grand Prix,Red Bull,Liam Lawson,Max Verstappen,23,12,12,4,0.0,12.0,0,0,0
2025,2,Chinese Grand Prix,Red Bull,Max Verstappen,Liam Lawson,27,210,4,12,12.0,0.0,1,1,1
2025,2,Chinese Grand Prix,Sauber,Gabriel Bortoleto,Nico Hülkenberg,20,1,14,15,0.0,0.0,1,0,1
2025,2,Chinese Grand Prix,Sauber,Nico Hülkenberg,Gabriel Bortoleto,37,228,15,14,0.0,0.0,0,1,1
2025,2,Chinese Grand Prix,Williams,Alexander Albon,Carlos Sainz,29,105,7,10,6.0,1.0,1,1,1
2025,2,Chinese Grand Prix,Williams,Carlos Sainz,Alexander Albon,30,207,10,7,1.0,6.0,0,0,0
2025,3,Japanese Grand Prix,Alpine F1 Team,Jack Doohan,Pierre Gasly,22,3,15,13,0.0,0.0,0,0,0
2025,3,Japanese Grand Prix,Alpine F1 Team,Pierre Gasly,Jack Doohan,29,155,13,15,0.0,0.0,1,1,1
2025,3,Japanese Grand Prix,Aston Martin,Fernando Alonso,Lance Stroll,43,403,11,20,0.0,0.0,1,1,1
2025,3,Japanese Grand Prix,Aston Martin,Lance Stroll,Fernando Alonso,26,168,20,11,0.0,0.0,0,0,0
2025,3,Japanese Grand Prix,Ferrari,Charles Leclerc,Lewis Hamilton,27,149,4,7,12.0,6.0,1,1,1
2025,3,Japanese Grand Prix,Ferrari,Lewis Hamilton,Charles Leclerc,40,358,7,4,6.0,12.0,0,0,0
2025,3,Japanese Grand Prix,Haas F1 Team,Esteban Ocon,Oliver Bearman,28,158,18,10,0.0,1.0,0,0,0
2025,3,Japanese Grand Prix,Haas F1 Team,Oliver Bearman,Esteban Ocon,19,5,10,18,1.0,0.0,1,1,1
2025,3,Japanese Grand Prix,McLaren,Lando Norris,Oscar Piastri,25,129,2,3,18.0,15.0,1,1,1
2025,3,Japanese Grand Prix,McLaren,Oscar Piastri,Lando Norris,24,48,3,2,15.0,18.0,0,0,1
2025,3,Japanese Grand Prix,Mercedes,Andrea Kimi Antonelli,George Russell,18,2,6,5,8.0,10.0,0,0,1
2025,3,Japanese Grand Prix,Mercedes,George Russell,Andrea Kimi Antonelli,27,130,5,6,10.0,8.0,1,1,1
2025,3,Japanese Grand Prix,RB F1 Team,Isack Hadjar,Liam Lawson,20,2,8,17,4.0,0.0,1,1,1
2025,3,Japanese Grand Prix,RB F1 Team,Liam Lawson,Isack Hadjar,23,13,17,8,0.0,4.0,0,0,0
2025,3,Japanese Grand Prix,Red Bull,Max Verstappen,Yuki Tsunoda,27,211,1,12,25.0,0.0,1,1,1
2025,3,Japanese Grand Prix,Red Bull,Yuki Tsunoda,Max Verstappen,24,90,12,1,0.0,25.0,0,0,0
2025,3,Japanese Grand Prix,Sauber,Gabriel Bortoleto,Nico Hülkenberg,20,2,19,16,0.0,0.0,0,0,0
2025,3,Japanese Grand Prix,Sauber,Nico Hülkenberg,Gabriel Bortoleto,37,229,16,19,0.0,0.0,1,1,1
2025,3,Japanese Grand Prix,Williams,Alexander Albon,Carlos Sainz,29,106,9,14,2.0,0.0,1,1,1
2025,3,Japanese Grand Prix,Williams,Carlos Sainz,Alexander Albon,30,208,14,9,0.0,2.0,0,0,0
2025,4,Bahrain Grand Prix,Alpine F1 Team,Jack Doohan,Pierre Gasly,22,4,14,7,0.0,6.0,0,0,0
2025,4,Bahrain Grand Prix,Alpine F1 Team,Pierre Gasly,Jack Doohan,29,156,7,14,6.0,0.0,1,1,1
2025,4,Bahrain Grand Prix,Aston Martin,Fernando Alonso,Lance Stroll,43,404,15,17,0.0,0.0,1,1,1
2025,4,Bahrain Grand Prix,Aston Martin,Lance Stroll,Fernando Alonso,26,169,17,15,0.0,0.0,0,0,0
2025,4,Bahrain Grand Prix,Ferrari,Charles Leclerc,Lewis Hamilton,27,150,4,5,12.0,10.0,1,1,1
2025,4,Bahrain Grand Prix,Ferrari,Lewis Hamilton,Charles Leclerc,40,359,5,4,10.0,12.0,0,0,1
2025,4,Bahrain Grand Prix,Haas F1 Team,Esteban Ocon,Oliver Bearman,28,159,8,10,4.0,1.0,1,1,1
2025,4,Bahrain Grand Prix,Haas F1 Team,Oliver Bearman,Esteban Ocon,19,6,10,8,1.0,4.0,0,0,0
2025,4,Bahrain Grand Prix,McLaren,Lando Norris,Oscar Piastri,25,130,3,1,15.0,25.0,0,0,0
2025,4,Bahrain Grand Prix,McLaren,Oscar Piastri,Lando Norris,24,49,1,3,25.0,15.0,1,1,1
2025,4,Bahrain Grand Prix,Mercedes,Andrea Kimi Antonelli,George Russell,18,3,11,2,0.0,18.0,0,0,0
2025,4,Bahrain Grand Prix,Mercedes,George Russell,Andrea Kimi Antonelli,27,131,2,11,18.0,0.0,1,1,1
2025,4,Bahrain Grand Prix,RB F1 Team,Isack Hadjar,Liam Lawson,20,3,13,16,0.0,0.0,1,1,1
2025,4,Bahrain Grand Prix,RB F1 Team,Liam Lawson,Isack Hadjar,23,14,16,13,0.0,0.0,0,0,0
2025,4,Bahrain Grand Prix,Red Bull,Max Verstappen,Yuki Tsunoda,27,212,6,9,8.0,2.0,1,1,1
2025,4,Bahrain Grand Prix,Red Bull,Yuki Tsunoda,Max Verstappen,24,91,9,6,2.0,8.0,0,0,0
2025,4,Bahrain Grand Prix,Williams,Alexander Albon,Carlos Sainz,29,107,,,,,,0,
2025,4,Bahrain Grand Prix,Williams,Carlos Sainz,Alexander Albon,30,209,,,,,,1,
2025,5,Saudi Arabian Grand Prix,Alpine F1 Team,Jack Doohan,Pierre Gasly,22,5,,,,,,0,
2025,5,Saudi Arabian Grand Prix,Alpine F1 Team,Pierre Gasly,Jack Doohan,29,157,,,,,,1,
2025,5,Saudi Arabian Grand Prix,Aston Martin,Fernando Alonso,Lance Stroll,43,405,11,16,0.0,0.0,1,1,1
2025,5,Saudi Arabian Grand Prix,Aston Martin,Lance Stroll,Fernando Alonso,26,170,16,11,0.0,0.0,0,0,0
2025,5,Saudi Arabian Grand Prix,Ferrari,Charles Leclerc,Lewis Hamilton,27,151,3,7,15.0,6.0,1,1,1
2025,5,Saudi Arabian Grand Prix,Ferrari,Lewis Hamilton,Charles Leclerc,40,360,7,3,6.0,15.0,0,0,0
2025,5,Saudi Arabian Grand Prix,Haas F1 Team,Esteban Ocon,Oliver Bearman,28,160,14,13,0.0,0.0,0,0,1
2025,5,Saudi Arabian Grand Prix,Haas F1 Team,Oliver Bearman,Esteban Ocon,19,7,13,14,0.0,0.0,1,1,1
2025,5,Saudi Arabian Grand Prix,McLaren,Lando Norris,Oscar Piastri,25,131,4,1,12.0,25.0,0,0,0
2025,5,Saudi Arabian Grand Prix,McLaren,Oscar Piastri,Lando Norris,24,50,1,4,25.0,12.0,1,1,1
2025,5,Saudi Arabian Grand Prix,Mercedes,Andrea Kimi Antonelli,George Russell,18,4,6,5,8.0,10.0,0,0,1
2025,5,Saudi Arabian Grand Prix,Mercedes,George Russell,Andrea Kimi Antonelli,27,132,5,6,10.0,8.0,1,1,1
2025,5,Saudi Arabian Grand Prix,RB F1 Team,Isack Hadjar,Liam Lawson,20,4,10,12,1.0,0.0,1,0,1
2025,5,Saudi Arabian Grand Prix,RB F1 Team,Liam Lawson,Isack Hadjar,23,15,12,10,0.0,1.0,0,1,0
2025,5,Saudi Arabian Grand Prix,Red Bull,Max Verstappen,Yuki Tsunoda,27,213,,,,,,1,
2025,5,Saudi Arabian Grand Prix,Red Bull,Yuki Tsunoda,Max Verstappen,24,92,,,,,,0,
2025,5,Saudi Arabian Grand Prix,Sauber,Gabriel Bortoleto,Nico Hülkenberg,20,4,18,15,0.0,0.0,0,0,0
2025,5,Saudi Arabian Grand Prix,Sauber,Nico Hülkenberg,Gabriel Bortoleto,37,231,15,18,0.0,0.0,1,1,1
2025,5,Saudi Arabian Grand Prix,Williams,Alexander Albon,Carlos Sainz,29,108,9,8,2.0,4.0,0,0,1
2025,5,Saudi Arabian Grand Prix,Williams,Carlos Sainz,Alexander Albon,30,210,8,9,4.0,2.0,1,1,1
2025,6,Miami Grand Prix,Aston Martin,Fernando Alonso,Lance Stroll,43,406,15,16,0.0,0.0,1,,1
2025,6,Miami Grand Prix,Aston Martin,Lance Stroll,Fernando Alonso,26,171,16,15,0.0,0.0,0,,1
2025,6,Miami Grand Prix,Ferrari,Charles Leclerc,Lewis Hamilton,27,152,7,8,6.0,4.0,1,,1
2025,6,Miami Grand Prix,Ferrari,Lewis Hamilton,Charles Leclerc,40,361,8,7,4.0,6.0,0,,1
2025,6,Miami Grand Prix,McLaren,Lando Norris,Oscar Piastri,25,132,2,1,18.0,25.0,0,,1
2025,6,Miami Grand Prix,McLaren,Oscar Piastri,Lando Norris,24,51,1,2,25.0,18.0,1,,1
2025,6,Miami Grand Prix,Mercedes,Andrea Kimi Antonelli,George Russell,18,5,6,3,8.0,15.0,0,,0
2025,6,Miami Grand Prix,Mercedes,George Russell,Andrea Kimi Antonelli,27,133,3,6,15.0,8.0,1,,1
2025,6,Miami Grand Prix,Red Bull,Max Verstappen,Yuki Tsunoda,27,214,4,10,12.0,1.0,1,,1
2025,6,Miami Grand Prix,Red Bull,Yuki Tsunoda,Max Verstappen,24,93,10,4,1.0,12.0,0,,0
2025,6,Miami Grand Prix,Williams,Alexander Albon,Carlos Sainz,29,109,5,9,10.0,2.0,1,,1
2025,6,Miami Grand Prix,Williams,Carlos Sainz,Alexander Albon,30,211,9,5,2.0,10.0,0,,0
2025,7,Emilia Romagna Grand Prix,Alpine F1 Team,Franco Colapinto,Pierre Gasly,21,9,16,13,0.0,0.0,0,0,0
2025,7,Emilia Romagna Grand Prix,Alpine F1 Team,Pierre Gasly,Franco Colapinto,29,159,13,16,0.0,0.0,1,1,1
2025,7,Emilia Romagna Grand Prix,Aston Martin,Fernando Alonso,Lance Stroll,43,407,11,15,0.0,0.0,1,1,1
2025,7,Emilia Romagna Grand Prix,Aston Martin,Lance Stroll,Fernando Alonso,26,172,15,11,0.0,0.0,0,0,0
2025,7,Emilia Romagna Grand Prix,Ferrari,Charles Leclerc,Lewis Hamilton,27,153,6,4,8.0,12.0,0,1,0
2025,7,Emilia Romagna Grand Prix,Ferrari,Lewis Hamilton,Charles Leclerc,40,362,4,6,12.0,8.0,1,0,1
2025,7,Emilia Romagna Grand Prix,Haas F1 Team,Esteban Ocon,Oliver Bearman,28,162,,,,,,0,
2025,7,Emilia Romagna Grand Prix,Haas F1 Team,Oliver Bearman,Esteban Ocon,20,9,,,,,,1,
2025,7,Emilia Romagna Grand Prix,McLaren,Lando Norris,Oscar Piastri,25,133,2,3,18.0,15.0,1,0,1
2025,7,Emilia Romagna Grand Prix,McLaren,Oscar Piastri,Lando Norris,24,52,3,2,15.0,18.0,0,1,1
2025,7,Emilia Romagna Grand Prix,Mercedes,Andrea Kimi Antonelli,George Russell,18,6,,,,,,0,
2025,7,Emilia Romagna Grand Prix,Mercedes,George Russell,Andrea Kimi Antonelli,27,134,,,,,,1,
2025,7,Emilia Romagna Grand Prix,RB F1 Team,Isack Hadjar,Liam Lawson,20,6,9,14,2.0,0.0,1,1,1
2025,7,Emilia Romagna Grand Prix,RB F1 Team,Liam Lawson,Isack Hadjar,23,17,14,9,0.0,2.0,0,0,0
2025,7,Emilia Romagna Grand Prix,Red Bull,Max Verstappen,Yuki Tsunoda,27,215,1,10,25.0,1.0,1,,1
2025,7,Emilia Romagna Grand Prix,Red Bull,Yuki Tsunoda,Max Verstappen,25,94,10,1,1.0,25.0,0,,0
2025,7,Emilia Romagna Grand Prix,Sauber,Gabriel Bortoleto,Nico Hülkenberg,20,6,18,12,0.0,0.0,0,1,0
2025,7,Emilia Romagna Grand Prix,Sauber,Nico Hülkenberg,Gabriel Bortoleto,37,233,12,18,0.0,0.0,1,0,1
2025,7,Emilia Romagna Grand Prix,Williams,Alexander Albon,Carlos Sainz,29,110,5,8,10.0,4.0,1,0,1
2025,7,Emilia Romagna Grand Prix,Williams,Carlos Sainz,Alexander Albon,30,212,8,5,4.0,10.0,0,1,0
2025,8,Monaco Grand Prix,Alpine F1 Team,Franco Colapinto,Pierre Gasly,21,10,,,,,,0,
2025,8,Monaco Grand Prix,Alpine F1 Team,Pierre Gasly,Franco Colapinto,29,160,,,,,,1,
2025,8,Monaco Grand Prix,Aston Martin,Fernando Alonso,Lance Stroll,43,408,,,,,,1,
2025,8,Monaco Grand Prix,Aston Martin,Lance Stroll,Fernando Alonso,26,173,,,,,,0,
2025,8,Monaco Grand Prix,Ferrari,Charles Leclerc,Lewis Hamilton,27,154,2,5,18.0,10.0,1,1,1
2025,8,Monaco Grand Prix,Ferrari,Lewis Hamilton,Charles Leclerc,40,363,5,2,10.0,18.0,0,0,0
2025,8,Monaco Grand Prix,Haas F1 Team,Esteban Ocon,Oliver Bearman,28,163,7,12,6.0,0.0,1,1,1
2025,8,Monaco Grand Prix,Haas F1 Team,Oliver Bearman,Esteban Ocon,20,10,12,7,0.0,6.0,0,0,0
2025,8,Monaco Grand Prix,McLaren,Lando Norris,Oscar Piastri,25,134,1,3,25.0,15.0,1,1,1
2025,8,Monaco Grand Prix,McLaren,Oscar Piastri,Lando Norris,24,53,3,1,15.0,25.0,0,0,0
2025,8,Monaco Grand Prix,Mercedes,Andrea Kimi Antonelli,George Russell,18,7,18,11,0.0,0.0,0,0,0
2025,8,Monaco Grand Prix,Mercedes,George Russell,Andrea Kimi Antonelli,27,135,11,18,0.0,0.0,1,1,1
2025,8,Monaco Grand Prix,RB F1 Team,Isack Hadjar,Liam Lawson,20,7,6,8,8.0,4.0,1,1,1
2025,8,Monaco Grand Prix,RB F1 Team,Liam Lawson,Isack Hadjar,23,18,8,6,4.0,8.0,0,0,0
2025,8,Monaco Grand Prix,Red Bull,Max Verstappen,Yuki Tsunoda,27,216,4,17,12.0,0.0,1,1,1
2025,8,Monaco Grand Prix,Red Bull,Yuki Tsunoda,Max Verstappen,25,95,17,4,0.0,12.0,0,0,0
2025,8,Monaco Grand Prix,Sauber,Gabriel Bortoleto,Nico Hülkenberg,20,7,14,16,0.0,0.0,1,0,1
2025,8,Monaco Grand Prix,Sauber,Nico Hülkenberg,Gabriel Bortoleto,37,234,16,14,0.0,0.0,0,1,0
2025,8,Monaco Grand Prix,Williams,Alexander Albon,Carlos Sainz,29,111,9,10,2.0,1.0,1,1,1
2025,8,Monaco Grand Prix,Williams,Carlos Sainz,Alexander Albon,30,213,10,9,1.0,2.0,0,0,1
2025,9,Spanish Grand Prix,Alpine F1 Team,Franco Colapinto,Pierre Gasly,22,11,15,8,0.0,4.0,0,0,0
2025,9,Spanish Grand Prix,Alpine F1 Team,Pierre Gasly,Franco Colapinto,29,161,8,15,4.0,0.0,1,1,1
2025,9,Spanish Grand Prix,Aston Martin,Fernando Alonso,Lance Stroll,43,409,,,,,,1,
2025,9,Spanish Grand Prix,Aston Martin,Lance Stroll,Fernando Alonso,26,174,,,,,,0,
2025,9,Spanish Grand Prix,Ferrari,Charles Leclerc,Lewis Hamilton,27,155,3,6,15.0,8.0,1,0,1
2025,9,Spanish Grand Prix,Ferrari,Lewis Hamilton,Charles Leclerc,40,364,6,3,8.0,15.0,0,1,0
2025,9,Spanish Grand Prix,Haas F1 Team,Esteban Ocon,Oliver Bearman,28,164,16,17,0.0,0.0,1,0,1
2025,9,Spanish Grand Prix,Haas F1 Team,Oliver Bearman,Esteban Ocon,20,11,17,16,0.0,0.0,0,1,1
2025,9,Spanish Grand Prix,McLaren,Lando Norris,Oscar Piastri,25,135,2,1,18.0,25.0,0,0,1
2025,9,Spanish Grand Prix,McLaren,Oscar Piastri,Lando Norris,24,54,1,2,25.0,18.0,1,1,1
2025,9,Spanish Grand Prix,Mercedes,Andrea Kimi Antonelli,George Russell,18,8,,,,,,0,
2025,9,Spanish Grand Prix,Mercedes,George Russell,Andrea Kimi Antonelli,27,136,,,,,,1,
2025,9,Spanish Grand Prix,RB F1 Team,Isack Hadjar,Liam Lawson,20,8,7,11,6.0,0.0,1,1,1
2025,9,Spanish Grand Prix,RB F1 Team,Liam Lawson,Isack Hadjar,23,19,11,7,0.0,6.0,0,0,0
2025,9,Spanish Grand Prix,Red Bull,Max Verstappen,Yuki Tsunoda,27,217,10,13,1.0,0.0,1,1,1
2025,9,Spanish Grand Prix,Red Bull,Yuki Tsunoda,Max Verstappen,25,96,13,10,0.0,1.0,0,0,0
2025,9,Spanish Grand Prix,Sauber,Gabriel Bortoleto,Nico Hülkenberg,20,8,12,5,0.0,10.0,0,1,0
2025,9,Spanish Grand Prix,Sauber,Nico Hülkenberg,Gabriel Bortoleto,37,235,5,12,10.0,0.0,1,0,1
2025,9,Spanish Grand Prix,Williams,Alexander Albon,Carlos Sainz,29,112,,,,,,1,
2025,9,Spanish Grand Prix,Williams,Carlos Sainz,Alexander Albon,30,214,,,,,,0,
2025,10,Canadian Grand Prix,Alpine F1 Team,Franco Colapinto,Pierre Gasly,22,12,13,15,0.0,0.0,1,1,1
2025,10,Canadian Grand Prix,Alpine F1 Team,Pierre Gasly,Franco Colapinto,29,162,15,13,0.0,0.0,0,0,0
2025,10,Canadian Grand Prix,Aston Martin,Fernando Alonso,Lance Stroll,43,410,7,17,6.0,0.0,1,1,1
2025,10,Canadian Grand Prix,Aston Martin,Lance Stroll,Fernando Alonso,26,174,17,7,0.0,6.0,0,0,0
2025,10,Canadian Grand Prix,Ferrari,Charles Leclerc,Lewis Hamilton,27,156,5,6,10.0,8.0,1,0,1
2025,10,Canadian Grand Prix,Ferrari,Lewis Hamilton,Charles Leclerc,40,365,6,5,8.0,10.0,0,1,1
2025,10,Canadian Grand Prix,Haas F1 Team,Esteban Ocon,Oliver Bearman,28,165,9,11,2.0,0.0,1,0,1
2025,10,Canadian Grand Prix,Haas F1 Team,Oliver Bearman,Esteban Ocon,20,12,11,9,0.0,2.0,0,1,0
2025,10,Canadian Grand Prix,McLaren,Lando Norris,Oscar Piastri,25,136,,,,,,0,
2025,10,Canadian Grand Prix,McLaren,Oscar Piastri,Lando Norris,24,55,,,,,,1,
2025,10,Canadian Grand Prix,Mercedes,Andrea Kimi Antonelli,George Russell,18,9,3,1,15.0,25.0,0,0,0
2025,10,Canadian Grand Prix,Mercedes,George Russell,Andrea Kimi Antonelli,27,137,1,3,25.0,15.0,1,1,1
2025,10,Canadian Grand Prix,RB F1 Team,Isack Hadjar,Liam Lawson,20,9,,,,,,1,
2025,10,Canadian Grand Prix,RB F1 Team,Liam Lawson,Isack Hadjar,23,20,,,,,,0,
2025,10,Canadian Grand Prix,Red Bull,Max Verstappen,Yuki Tsunoda,27,218,2,12,18.0,0.0,1,1,1
2025,10,Canadian Grand Prix,Red Bull,Yuki Tsunoda,Max Verstappen,25,97,12,2,0.0,18.0,0,0,0
2025,10,Canadian Grand Prix,Sauber,Gabriel Bortoleto,Nico Hülkenberg,20,9,14,8,0.0,4.0,0,0,0
2025,10,Canadian Grand Prix,Sauber,Nico Hülkenberg,Gabriel Bortoleto,37,236,8,14,4.0,0.0,1,1,1
2025,10,Canadian Grand Prix,Williams,Alexander Albon,Carlos Sainz,29,113,,,,,,1,
2025,10,Canadian Grand Prix,Williams,Carlos Sainz,Alexander Albon,30,215,,,,,,0,
2025,11,Austrian Grand Prix,Alpine F1 Team,Franco Colapinto,Pierre Gasly,22,13,15,13,0.0,0.0,0,0,0
2025,11,Austrian Grand Prix,Alpine F1 Team,Pierre Gasly,Franco Colapinto,29,163,13,15,0.0,0.0,1,1,1
2025,11,Austrian Grand Prix,Aston Martin,Fernando Alonso,Lance Stroll,43,411,7,14,6.0,0.0,1,1,1
2025,11,Austrian Grand Prix,Aston Martin,Lance Stroll,Fernando Alonso,26,175,14,7,0.0,6.0,0,0,0
2025,11,Austrian Grand Prix,Ferrari,Charles Leclerc,Lewis Hamilton,27,157,3,4,15.0,12.0,1,1,1
2025,11,Austrian Grand Prix,Ferrari,Lewis Hamilton,Charles Leclerc,40,366,4,3,12.0,15.0,0,0,1
2025,11,Austrian Grand Prix,Haas F1 Team,Esteban Ocon,Oliver Bearman,28,166,10,11,1.0,0.0,1,0,1
2025,11,Austrian Grand Prix,Haas F1 Team,Oliver Bearman,Esteban Ocon,20,13,11,10,0.0,1.0,0,1,1
2025,11,Austrian Grand Prix,McLaren,Lando Norris,Oscar Piastri,25,137,1,2,25.0,18.0,1,1,1
2025,11,Austrian Grand Prix,McLaren,Oscar Piastri,Lando Norris,24,56,2,1,18.0,25.0,0,0,1
2025,11,Austrian Grand Prix,Mercedes,Andrea Kimi Antonelli,George Russell,18,10,,,,,,0,
2025,11,Austrian Grand Prix,Mercedes,George Russell,Andrea Kimi Antonelli,27,138,,,,,,1,
2025,11,Austrian Grand Prix,RB F1 Team,Isack Hadjar,Liam Lawson,20,10,12,6,0.0,8.0,0,0,0
2025,11,Austrian Grand Prix,RB F1 Team,Liam Lawson,Isack Hadjar,23,21,6,12,8.0,0.0,1,1,1
2025,11,Austrian Grand Prix,Red Bull,Max Verstappen,Yuki Tsunoda,27,219,,,,,,1,
2025,11,Austrian Grand Prix,Red Bull,Yuki Tsunoda,Max Verstappen,25,98,,,,,,0,
2025,11,Austrian Grand Prix,Sauber,Gabriel Bortoleto,Nico Hülkenberg,20,10,8,9,4.0,2.0,1,1,1
2025,11,Austrian Grand Prix,Sauber,Nico Hülkenberg,Gabriel Bortoleto,37,237,9,8,2.0,4.0,0,0,1
2025,11,Austrian Grand Prix,Williams,Alexander Albon,Carlos Sainz,29,114,,,,,,1,
2025,11,Austrian Grand Prix,Williams,Carlos Sainz,Alexander Albon,30,216,,,,,,0,
2025,12,British Grand Prix,Alpine F1 Team,Franco Colapinto,Pierre Gasly,22,14,,,,,,0,
2025,12,British Grand Prix,Alpine F1 Team,Pierre Gasly,Franco Colapinto,29,164,,,,,,1,
2025,12,British Grand Prix,Aston Martin,Fernando Alonso,Lance Stroll,43,412,9,7,2.0,6.0,0,1,0
2025,12,British Grand Prix,Aston Martin,Lance Stroll,Fernando Alonso,26,176,7,9,6.0,2.0,1,0,1
2025,12,British Grand Prix,Ferrari,Charles Leclerc,Lewis Hamilton,27,158,14,4,0.0,12.0,0,0,0
2025,12,British Grand Prix,Ferrari,Lewis Hamilton,Charles Leclerc,40,367,4,14,12.0,0.0,1,1,1
2025,12,British Grand Prix,Haas F1 Team,Esteban Ocon,Oliver Bearman,28,167,13,11,0.0,0.0,0,0,0
2025,12,British Grand Prix,Haas F1 Team,Oliver Bearman,Esteban Ocon,20,14,11,13,0.0,0.0,1,1,1
2025,12,British Grand Prix,McLaren,Lando Norris,Oscar Piastri,25,138,1,2,25.0,18.0,1,0,1
2025,12,British Grand Prix,McLaren,Oscar Piastri,Lando Norris,24,57,2,1,18.0,25.0,0,1,1
2025,12,British Grand Prix,Mercedes,Andrea Kimi Antonelli,George Russell,18,11,,,,,,0,
2025,12,British Grand Prix,Mercedes,George Russell,Andrea Kimi Antonelli,27,139,,,,,,1,
2025,12,British Grand Prix,RB F1 Team,Isack Hadjar,Liam Lawson,20,11,,,,,,1,
2025,12,British Grand Prix,RB F1 Team,Liam Lawson,Isack Hadjar,23,22,,,,,,0,
2025,12,British Grand Prix,Red Bull,Max Verstappen,Yuki Tsunoda,27,220,5,15,10.0,0.0,1,1,1
2025,12,British Grand Prix,Red Bull,Yuki Tsunoda,Max Verstappen,25,99,15,5,0.0,10.0,0,0,0
2025,12,British Grand Prix,Sauber,Gabriel Bortoleto,Nico Hülkenberg,20,11,,,,,,1,
2025,12,British Grand Prix,Sauber,Nico Hülkenberg,Gabriel Bortoleto,37,238,,,,,,0,
2025,12,British Grand Prix,Williams,Alexander Albon,Carlos Sainz,29,115,8,12,4.0,0.0,1,0,1
2025,12,British Grand Prix,Williams,Carlos Sainz,Alexander Albon,30,216,12,8,0.0,4.0,0,1,0
2025,13,Belgian Grand Prix,Alpine F1 Team,Franco Colapinto,Pierre Gasly,22,14,19,10,0.0,1.0,0,0,0
2025,13,Belgian Grand Prix,Alpine F1 Team,Pierre Gasly,Franco Colapinto,29,165,10,19,1.0,0.0,1,1,1
2025,13,Belgian Grand Prix,Aston Martin,Fernando Alonso,Lance Stroll,43,413,17,14,0.0,0.0,0,1,0
2025,13,Belgian Grand Prix,Aston Martin,Lance Stroll,Fernando Alonso,26,177,14,17,0.0,0.0,1,0,1
2025,13,Belgian Grand Prix,Ferrari,Charles Leclerc,Lewis Hamilton,27,159,3,7,15.0,6.0,1,1,1
2025,13,Belgian Grand Prix,Ferrari,Lewis Hamilton,Charles Leclerc,40,368,7,3,6.0,15.0,0,0,0
2025,13,Belgian Grand Prix,Haas F1 Team,Esteban Ocon,Oliver Bearman,28,168,15,11,0.0,0.0,0,1,0
2025,13,Belgian Grand Prix,Haas F1 Team,Oliver Bearman,Esteban Ocon,20,15,11,15,0.0,0.0,1,0,1
2025,13,Belgian Grand Prix,McLaren,Lando Norris,Oscar Piastri,25,139,2,1,18.0,25.0,0,1,1
2025,13,Belgian Grand Prix,McLaren,Oscar Piastri,Lando Norris,24,58,1,2,25.0,18.0,1,0,1
2025,13,Belgian Grand Prix,Mercedes,Andrea Kimi Antonelli,George Russell,18,12,16,5,0.0,10.0,0,0,0
2025,13,Belgian Grand Prix,Mercedes,George Russell,Andrea Kimi Antonelli,27,140,5,16,10.0,0.0,1,1,1
2025,13,Belgian Grand Prix,RB F1 Team,Isack Hadjar,Liam Lawson,20,12,20,8,0.0,4.0,0,1,0
2025,13,Belgian Grand Prix,RB F1 Team,Liam Lawson,Isack Hadjar,23,23,8,20,4.0,0.0,1,0,1
2025,13,Belgian Grand Prix,Red Bull,Max Verstappen,Yuki Tsunoda,27,221,4,13,12.0,0.0,1,1,1
2025,13,Belgian Grand Prix,Red Bull,Yuki Tsunoda,Max Verstappen,25,100,13,4,0.0,12.0,0,0,0
2025,13,Belgian Grand Prix,Sauber,Gabriel Bortoleto,Nico Hülkenberg,20,12,9,12,2.0,0.0,1,1,1
2025,13,Belgian Grand Prix,Sauber,Nico Hülkenberg,Gabriel Bortoleto,37,239,12,9,0.0,2.0,0,0,0
2025,13,Belgian Grand Prix,Williams,Alexander Albon,Carlos Sainz,29,116,6,18,8.0,0.0,1,1,1
2025,13,Belgian Grand Prix,Williams,Carlos Sainz,Alexander Albon,30,217,18,6,0.0,8.0,0,0,0
2025,14,Hungarian Grand Prix,Alpine F1 Team,Franco Colapinto,Pierre Gasly,22,15,18,19,0.0,0.0,1,1,1
2025,14,Hungarian Grand Prix,Alpine F1 Team,Pierre Gasly,Franco Colapinto,29,166,19,18,0.0,0.0,0,0,1
2025,14,Hungarian Grand Prix,Aston Martin,Fernando Alonso,Lance Stroll,44,414,5,7,10.0,6.0,1,1,1
2025,14,Hungarian Grand Prix,Aston Martin,Lance Stroll,Fernando Alonso,26,178,7,5,6.0,10.0,0,0,0
2025,14,Hungarian Grand Prix,Ferrari,Charles Leclerc,Lewis Hamilton,27,160,4,12,12.0,0.0,1,1,1
2025,14,Hungarian Grand Prix,Ferrari,Lewis Hamilton,Charles Leclerc,40,369,12,4,0.0,12.0,0,0,0
2025,14,Hungarian Grand Prix,Haas F1 Team,Esteban Ocon,Oliver Bearman,28,169,,,,,,0,
2025,14,Hungarian Grand Prix,Haas F1 Team,Oliver Bearman,Esteban Ocon,20,16,,,,,,1,
2025,14,Hungarian Grand Prix,McLaren,Lando Norris,Oscar Piastri,25,140,1,2,25.0,18.0,1,0,1
2025,14,Hungarian Grand Prix,McLaren,Oscar Piastri,Lando Norris,24,59,2,1,18.0,25.0,0,1,1
2025,14,Hungarian Grand Prix,Mercedes,Andrea Kimi Antonelli,George Russell,18,13,10,3,1.0,15.0,0,0,0
2025,14,Hungarian Grand Prix,Mercedes,George Russell,Andrea Kimi Antonelli,27,141,3,10,15.0,1.0,1,1,1
2025,14,Hungarian Grand Prix,RB F1 Team,Isack Hadjar,Liam Lawson,20,13,11,8,0.0,4.0,0,0,0
2025,14,Hungarian Grand Prix,RB F1 Team,Liam Lawson,Isack Hadjar,23,24,8,11,4.0,0.0,1,1,1
2025,14,Hungarian Grand Prix,Red Bull,Max Verstappen,Yuki Tsunoda,27,222,9,17,2.0,0.0,1,1,1
2025,14,Hungarian Grand Prix,Red Bull,Yuki Tsunoda,Max Verstappen,25,101,17,9,0.0,2.0,0,0,0
2025,14,Hungarian Grand Prix,Sauber,Gabriel Bortoleto,Nico Hülkenberg,20,13,6,13,8.0,0.0,1,1,1
2025,14,Hungarian Grand Prix,Sauber,Nico Hülkenberg,Gabriel Bortoleto,37,240,13,6,0.0,8.0,0,0,0
2025,14,Hungarian Grand Prix,Williams,Alexander Albon,Carlos Sainz,29,117,15,14,0.0,0.0,0,0,1
2025,14,Hungarian Grand Prix,Williams,Carlos Sainz,Alexander Albon,30,218,14,15,0.0,0.0,1,1,1
2025,15,Dutch Grand Prix,Alpine F1 Team,Franco Colapinto,Pierre Gasly,22,16,11,17,0.0,0.0,1,0,1
2025,15,Dutch Grand Prix,Alpine F1 Team,Pierre Gasly,Franco Colapinto,29,167,17,11,0.0,0.0,0,1,0
2025,15,Dutch Grand Prix,Aston Martin,Fernando Alonso,Lance Stroll,44,415,8,7,4.0,6.0,0,,1
2025,15,Dutch Grand Prix,Aston Martin,Lance Stroll,Fernando Alonso,26,179,7,8,6.0,4.0,1,,1
2025,15,Dutch Grand Prix,Ferrari,Charles Leclerc,Lewis Hamilton,27,161,,,,,,1,
2025,15,Dutch Grand Prix,Ferrari,Lewis Hamilton,Charles Leclerc,40,370,,,,,,0,
2025,15,Dutch Grand Prix,Haas F1 Team,Esteban Ocon,Oliver Bearman,28,170,10,6,1.0,8.0,0,1,0
2025,15,Dutch Grand Prix,Haas F1 Team,Oliver Bearman,Esteban Ocon,20,17,6,10,8.0,1.0,1,0,1
2025,15,Dutch Grand Prix,McLaren,Lando Norris,Oscar Piastri,25,141,,,,,,0,
2025,15,Dutch Grand Prix,McLaren,Oscar Piastri,Lando Norris,24,60,,,,,,1,
2025,15,Dutch Grand Prix,Mercedes,Andrea Kimi Antonelli,George Russell,19,14,16,4,0.0,12.0,0,0,0
2025,15,Dutch Grand Prix,Mercedes,George Russell,Andrea Kimi Antonelli,27,142,4,16,12.0,0.0,1,1,1
2025,15,Dutch Grand Prix,RB F1 Team,Isack Hadjar,Liam Lawson,20,14,3,12,15.0,0.0,1,1,1
2025,15,Dutch Grand Prix,RB F1 Team,Liam Lawson,Isack Hadjar,23,25,12,3,0.0,15.0,0,0,0
2025,15,Dutch Grand Prix,Red Bull,Max Verstappen,Yuki Tsunoda,27,223,2,9,18.0,2.0,1,1,1
2025,15,Dutch Grand Prix,Red Bull,Yuki Tsunoda,Max Verstappen,25,102,9,2,2.0,18.0,0,0,0
2025,15,Dutch Grand Prix,Sauber,Gabriel Bortoleto,Nico Hülkenberg,20,14,15,14,0.0,0.0,0,1,1
2025,15,Dutch Grand Prix,Sauber,Nico Hülkenberg,Gabriel Bortoleto,38,241,14,15,0.0,0.0,1,0,1
2025,15,Dutch Grand Prix,Williams,Alexander Albon,Carlos Sainz,29,118,5,13,10.0,0.0,1,0,1
2025,15,Dutch Grand Prix,Williams,Carlos Sainz,Alexander Albon,30,219,13,5,0.0,10.0,0,1,0
2025,16,Italian Grand Prix,Alpine F1 Team,Franco Colapinto,Pierre Gasly,22,17,17,16,0.0,0.0,0,1,1
2025,16,Italian Grand Prix,Alpine F1 Team,Pierre Gasly,Franco Colapinto,29,168,16,17,0.0,0.0,1,0,1
2025,16,Italian Grand Prix,Aston Martin,Fernando Alonso,Lance Stroll,44,416,,,,,,1,
2025,16,Italian Grand Prix,Aston Martin,Lance Stroll,Fernando Alonso,26,180,,,,,,0,
2025,16,Italian Grand Prix,Ferrari,Charles Leclerc,Lewis Hamilton,27,162,4,6,12.0,8.0,1,1,1
2025,16,Italian Grand Prix,Ferrari,Lewis Hamilton,Charles Leclerc,40,371,6,4,8.0,12.0,0,0,0
2025,16,Italian Grand Prix,Haas F1 Team,Esteban Ocon,Oliver Bearman,28,171,15,12,0.0,0.0,0,0,0
2025,16,Italian Grand Prix,Haas F1 Team,Oliver Bearman,Esteban Ocon,20,18,12,15,0.0,0.0,1,1,1
2025,16,Italian Grand Prix,McLaren,Lando Norris,Oscar Piastri,25,142,2,3,18.0,15.0,1,1,1
2025,16,Italian Grand Prix,McLaren,Oscar Piastri,Lando Norris,24,61,3,2,15.0,18.0,0,0,1
2025,16,Italian Grand Prix,Mercedes,Andrea Kimi Antonelli,George Russell,19,15,9,5,2.0,10.0,0,0,0
2025,16,Italian Grand Prix,Mercedes,George Russell,Andrea Kimi Antonelli,27,143,5,9,10.0,2.0,1,1,1
2025,16,Italian Grand Prix,RB F1 Team,Isack Hadjar,Liam Lawson,20,15,10,14,1.0,0.0,1,1,1
2025,16,Italian Grand Prix,RB F1 Team,Liam Lawson,Isack Hadjar,23,26,14,10,0.0,1.0,0,0,0
2025,16,Italian Grand Prix,Red Bull,Max Verstappen,Yuki Tsunoda,27,224,1,13,25.0,0.0,1,1,1
2025,16,Italian Grand Prix,Red Bull,Yuki Tsunoda,Max Verstappen,25,103,13,1,0.0,25.0,0,0,0
2025,16,Italian Grand Prix,Sauber,Gabriel Bortoleto,Nico Hülkenberg,20,15,,,,,,1,
2025,16,Italian Grand Prix,Sauber,Nico Hülkenberg,Gabriel Bortoleto,38,242,,,,,,0,
2025,16,Italian Grand Prix,Williams,Alexander Albon,Carlos Sainz,29,119,7,11,6.0,0.0,1,0,1
2025,16,Italian Grand Prix,Williams,Carlos Sainz,Alexander Albon,31,220,11,7,0.0,6.0,0,1,0
2025,17,Azerbaijan Grand Prix,Alpine F1 Team,Franco Colapinto,Pierre Gasly,22,18,19,18,0.0,0.0,0,1,1
2025,17,Azerbaijan Grand Prix,Alpine F1 Team,Pierre Gasly,Franco Colapinto,29,169,18,19,0.0,0.0,1,0,1
2025,17,Azerbaijan Grand Prix,Aston Martin,Fernando Alonso,Lance Stroll,44,417,15,17,0.0,0.0,1,1,1
2025,17,Azerbaijan Grand Prix,Aston Martin,Lance Stroll,Fernando Alonso,26,181,17,15,0.0,0.0,0,0,0
2025,17,Azerbaijan Grand Prix,Ferrari,Charles Leclerc,Lewis Hamilton,27,163,9,8,2.0,4.0,0,1,1
2025,17,Azerbaijan Grand Prix,Ferrari,Lewis Hamilton,Charles Leclerc,40,372,8,9,4.0,2.0,1,0,1
2025,17,Azerbaijan Grand Prix,Haas F1 Team,Esteban Ocon,Oliver Bearman,29,172,14,12,0.0,0.0,0,,0
2025,17,Azerbaijan Grand Prix,Haas F1 Team,Oliver Bearman,Esteban Ocon,20,19,12,14,0.0,0.0,1,,1
2025,17,Azerbaijan Grand Prix,McLaren,Lando Norris,Oscar Piastri,25,143,,,,,,1,
2025,17,Azerbaijan Grand Prix,McLaren,Oscar Piastri,Lando Norris,24,62,,,,,,0,
2025,17,Azerbaijan Grand Prix,Mercedes,Andrea Kimi Antonelli,George Russell,19,16,4,2,12.0,18.0,0,1,0
2025,17,Azerbaijan Grand Prix,Mercedes,George Russell,Andrea Kimi Antonelli,27,144,2,4,18.0,12.0,1,0,1
2025,17,Azerbaijan Grand Prix,RB F1 Team,Isack Hadjar,Liam Lawson,20,16,10,5,1.0,10.0,0,0,0
2025,17,Azerbaijan Grand Prix,RB F1 Team,Liam Lawson,Isack Hadjar,23,27,5,10,10.0,1.0,1,1,1
2025,17,Azerbaijan Grand Prix,Red Bull,Max Verstappen,Yuki Tsunoda,27,225,1,6,25.0,8.0,1,1,1
2025,17,Azerbaijan Grand Prix,Red Bull,Yuki Tsunoda,Max Verstappen,25,104,6,1,8.0,25.0,0,0,0
2025,17,Azerbaijan Grand Prix,Sauber,Gabriel Bortoleto,Nico Hülkenberg,20,16,11,16,0.0,0.0,1,1,1
2025,17,Azerbaijan Grand Prix,Sauber,Nico Hülkenberg,Gabriel Bortoleto,38,242,16,11,0.0,0.0,0,0,0
2025,17,Azerbaijan Grand Prix,Williams,Alexander Albon,Carlos Sainz,29,120,13,3,0.0,15.0,0,0,0
2025,17,Azerbaijan Grand Prix,Williams,Carlos Sainz,Alexander Albon,31,221,3,13,15.0,0.0,1,1,1
2025,18,Singapore Grand Prix,Alpine F1 Team,Franco Colapinto,Pierre Gasly,22,19,16,19,0.0,0.0,1,1,1
2025,18,Singapore Grand Prix,Alpine F1 Team,Pierre Gasly,Franco Colapinto,29,170,19,16,0.0,0.0,0,0,0
2025,18,Singapore Grand Prix,Aston Martin,Fernando Alonso,Lance Stroll,44,418,7,13,6.0,0.0,1,1,1
2025,18,Singapore Grand Prix,Aston Martin,Lance Stroll,Fernando Alonso,26,182,13,7,0.0,6.0,0,0,0
2025,18,Singapore Grand Prix,Ferrari,Charles Leclerc,Lewis Hamilton,27,164,6,8,8.0,4.0,1,0,1
2025,18,Singapore Grand Prix,Ferrari,Lewis Hamilton,Charles Leclerc,40,373,8,6,4.0,8.0,0,1,0
2025,18,Singapore Grand Prix,Haas F1 Team,Esteban Ocon,Oliver Bearman,29,173,18,9,0.0,2.0,0,0,0
2025,18,Singapore Grand Prix,Haas F1 Team,Oliver Bearman,Esteban Ocon,20,20,9,18,2.0,0.0,1,1,1
2025,18,Singapore Grand Prix,McLaren,Lando Norris,Oscar Piastri,25,144,3,4,15.0,12.0,1,0,1
2025,18,Singapore Grand Prix,McLaren,Oscar Piastri,Lando Norris,24,63,4,3,12.0,15.0,0,1,1
2025,18,Singapore Grand Prix,Mercedes,Andrea Kimi Antonelli,George Russell,19,17,5,1,10.0,25.0,0,0,0
2025,18,Singapore Grand Prix,Mercedes,George Russell,Andrea Kimi Antonelli,27,145,1,5,25.0,10.0,1,1,1
2025,18,Singapore Grand Prix,RB F1 Team,Isack Hadjar,Liam Lawson,21,17,11,15,0.0,0.0,1,1,1
2025,18,Singapore Grand Prix,RB F1 Team,Liam Lawson,Isack Hadjar,23,28,15,11,0.0,0.0,0,0,0
2025,18,Singapore Grand Prix,Red Bull,Max Verstappen,Yuki Tsunoda,28,226,2,12,18.0,0.0,1,1,1
2025,18,Singapore Grand Prix,Red Bull,Yuki Tsunoda,Max Verstappen,25,105,12,2,0.0,18.0,0,0,0
2025,18,Singapore Grand Prix,Sauber,Gabriel Bortoleto,Nico Hülkenberg,20,17,17,20,0.0,0.0,1,0,1
2025,18,Singapore Grand Prix,Sauber,Nico Hülkenberg,Gabriel Bortoleto,38,243,20,17,0.0,0.0,0,1,0
2025,18,Singapore Grand Prix,Williams,Alexander Albon,Carlos Sainz,29,121,14,10,0.0,1.0,0,,0
2025,18,Singapore Grand Prix,Williams,Carlos Sainz,Alexander Albon,31,222,10,14,1.0,0.0,1,,1
2025,19,United States Grand Prix,Alpine F1 Team,Franco Colapinto,Pierre Gasly,22,20,17,19,0.0,0.0,1,0,1
2025,19,United States Grand Prix,Alpine F1 Team,Pierre Gasly,Franco Colapinto,29,171,19,17,0.0,0.0,0,1,0
2025,19,United States Grand Prix,Aston Martin,Fernando Alonso,Lance Stroll,44,419,10,12,1.0,0.0,1,1,1
2025,19,United States Grand Prix,Aston Martin,Lance Stroll,Fernando Alonso,26,183,12,10,0.0,1.0,0,0,0
2025,19,United States Grand Prix,Ferrari,Charles Leclerc,Lewis Hamilton,28,165,3,4,15.0,12.0,1,1,1
2025,19,United States Grand Prix,Ferrari,Lewis Hamilton,Charles Leclerc,40,374,4,3,12.0,15.0,0,0,1
2025,19,United States Grand Prix,Haas F1 Team,Esteban Ocon,Oliver Bearman,29,174,15,9,0.0,2.0,0,0,0
2025,19,United States Grand Prix,Haas F1 Team,Oliver Bearman,Esteban Ocon,20,21,9,15,2.0,0.0,1,1,1
2025,19,United States Grand Prix,McLaren,Lando Norris,Oscar Piastri,25,145,2,5,18.0,10.0,1,1,1
2025,19,United States Grand Prix,McLaren,Oscar Piastri,Lando Norris,24,64,5,2,10.0,18.0,0,0,0
2025,19,United States Grand Prix,Mercedes,Andrea Kimi Antonelli,George Russell,19,18,13,6,0.0,8.0,0,0,0
2025,19,United States Grand Prix,Mercedes,George Russell,Andrea Kimi Antonelli,27,146,6,13,8.0,0.0,1,1,1
2025,19,United States Grand Prix,RB F1 Team,Isack Hadjar,Liam Lawson,21,18,16,11,0.0,0.0,0,,0
2025,19,United States Grand Prix,RB F1 Team,Liam Lawson,Isack Hadjar,23,29,11,16,0.0,0.0,1,,1
2025,19,United States Grand Prix,Red Bull,Max Verstappen,Yuki Tsunoda,28,227,1,7,25.0,6.0,1,1,1
2025,19,United States Grand Prix,Red Bull,Yuki Tsunoda,Max Verstappen,25,106,7,1,6.0,25.0,0,0,0
2025,19,United States Grand Prix,Sauber,Gabriel Bortoleto,Nico Hülkenberg,21,18,18,8,0.0,4.0,0,0,0
2025,19,United States Grand Prix,Sauber,Nico Hülkenberg,Gabriel Bortoleto,38,244,8,18,4.0,0.0,1,1,1
2025,19,United States Grand Prix,Williams,Alexander Albon,Carlos Sainz,29,122,,,,,,0,
2025,19,United States Grand Prix,Williams,Carlos Sainz,Alexander Albon,31,223,,,,,,1,
2025,20,Mexico City Grand Prix,Alpine F1 Team,Franco Colapinto,Pierre Gasly,22,21,16,15,0.0,0.0,0,0,1
2025,20,Mexico City Grand Prix,Alpine F1 Team,Pierre Gasly,Franco Colapinto,29,172,15,16,0.0,0.0,1,1,1
2025,20,Mexico City Grand Prix,Aston Martin,Fernando Alonso,Lance Stroll,44,420,,,,,,1,
2025,20,Mexico City Grand Prix,Aston Martin,Lance Stroll,Fernando Alonso,26,184,,,,,,0,
2025,20,Mexico City Grand Prix,Ferrari,Charles Leclerc,Lewis Hamilton,28,166,2,8,18.0,4.0,1,1,1
2025,20,Mexico City Grand Prix,Ferrari,Lewis Hamilton,Charles Leclerc,40,375,8,2,4.0,18.0,0,0,0
2025,20,Mexico City Grand Prix,Haas F1 Team,Esteban Ocon,Oliver Bearman,29,175,9,4,2.0,12.0,0,0,0
2025,20,Mexico City Grand Prix,Haas F1 Team,Oliver Bearman,Esteban Ocon,20,22,4,9,12.0,2.0,1,1,1
2025,20,Mexico City Grand Prix,McLaren,Lando Norris,Oscar Piastri,25,146,1,5,25.0,10.0,1,1,1
2025,20,Mexico City Grand Prix,McLaren,Oscar Piastri,Lando Norris,24,65,5,1,10.0,25.0,0,0,0
2025,20,Mexico City Grand Prix,Mercedes,Andrea Kimi Antonelli,George Russell,19,19,6,7,8.0,6.0,1,0,1
2025,20,Mexico City Grand Prix,Mercedes,George Russell,Andrea Kimi Antonelli,27,147,7,6,6.0,8.0,0,1,1
2025,20,Mexico City Grand Prix,RB F1 Team,Isack Hadjar,Liam Lawson,21,19,,,,,,1,
2025,20,Mexico City Grand Prix,RB F1 Team,Liam Lawson,Isack Hadjar,23,30,,,,,,0,
2025,20,Mexico City Grand Prix,Red Bull,Max Verstappen,Yuki Tsunoda,28,228,3,11,15.0,0.0,1,1,1
2025,20,Mexico City Grand Prix,Red Bull,Yuki Tsunoda,Max Verstappen,25,107,11,3,0.0,15.0,0,0,0
2025,20,Mexico City Grand Prix,Sauber,Gabriel Bortoleto,Nico Hülkenberg,21,19,,,,,,0,
2025,20,Mexico City Grand Prix,Sauber,Nico Hülkenberg,Gabriel Bortoleto,38,245,,,,,,1,
2025,20,Mexico City Grand Prix,Williams,Alexander Albon,Carlos Sainz,29,123,,,,,,0,
2025,20,Mexico City Grand Prix,Williams,Carlos Sainz,Alexander Albon,31,224,,,,,,1,
2025,21,São Paulo Grand Prix,Alpine F1 Team,Franco Colapinto,Pierre Gasly,22,22,15,10,0.0,1.0,0,0,0
2025,21,São Paulo Grand Prix,Alpine F1 Team,Pierre Gasly,Franco Colapinto,29,173,10,15,1.0,0.0,1,1,1
2025,21,São Paulo Grand Prix,Aston Martin,Fernando Alonso,Lance Stroll,44,421,14,16,0.0,0.0,1,1,1
2025,21,São Paulo Grand Prix,Aston Martin,Lance Stroll,Fernando Alonso,27,185,16,14,0.0,0.0,0,0,0
2025,21,São Paulo Grand Prix,Ferrari,Charles Leclerc,Lewis Hamilton,28,167,,,,,,1,
2025,21,São Paulo Grand Prix,Ferrari,Lewis Hamilton,Charles Leclerc,40,376,,,,,,0,
2025,21,São Paulo Grand Prix,Haas F1 Team,Esteban Ocon,Oliver Bearman,29,176,12,6,0.0,8.0,0,0,0
2025,21,São Paulo Grand Prix,Haas F1 Team,Oliver Bearman,Esteban Ocon,20,23,6,12,8.0,0.0,1,1,1
2025,21,São Paulo Grand Prix,McLaren,Lando Norris,Oscar Piastri,25,147,1,5,25.0,10.0,1,1,1
2025,21,São Paulo Grand Prix,McLaren,Oscar Piastri,Lando Norris,24,66,5,1,10.0,25.0,0,0,0
2025,21,São Paulo Grand Prix,Mercedes,Andrea Kimi Antonelli,George Russell,19,20,2,4,18.0,12.0,1,1,1
2025,21,São Paulo Grand Prix,Mercedes,George Russell,Andrea Kimi Antonelli,27,148,4,2,12.0,18.0,0,0,0
2025,21,São Paulo Grand Prix,RB F1 Team,Isack Hadjar,Liam Lawson,21,20,8,7,4.0,6.0,0,1,1
2025,21,São Paulo Grand Prix,RB F1 Team,Liam Lawson,Isack Hadjar,23,31,7,8,6.0,4.0,1,0,1
2025,21,São Paulo Grand Prix,Red Bull,Max Verstappen,Yuki Tsunoda,28,229,3,17,15.0,0.0,1,1,1
2025,21,São Paulo Grand Prix,Red Bull,Yuki Tsunoda,Max Verstappen,25,108,17,3,0.0,15.0,0,0,0
2025,21,São Paulo Grand Prix,Williams,Alexander Albon,Carlos Sainz,29,124,11,13,0.0,0.0,1,1,1
2025,21,São Paulo Grand Prix,Williams,Carlos Sainz,Alexander Albon,31,225,13,11,0.0,0.0,0,0,0
2025,22,Las Vegas Grand Prix,Alpine F1 Team,Franco Colapinto,Pierre Gasly,22,23,15,13,0.0,0.0,0,0,0
2025,22,Las Vegas Grand Prix,Alpine F1 Team,Pierre Gasly,Franco Colapinto,29,174,13,15,0.0,0.0,1,1,1
2025,22,Las Vegas Grand Prix,Aston Martin,Fernando Alonso,Lance Stroll,44,422,,,,,,1,
2025,22,Las Vegas Grand Prix,Aston Martin,Lance Stroll,Fernando Alonso,27,186,,,,,,0,
2025,22,Las Vegas Grand Prix,Ferrari,Charles Leclerc,Lewis Hamilton,28,168,4,8,12.0,4.0,1,1,1
2025,22,Las Vegas Grand Prix,Ferrari,Lewis Hamilton,Charles Leclerc,40,377,8,4,4.0,12.0,0,0,0
2025,22,Las Vegas Grand Prix,Haas F1 Team,Esteban Ocon,Oliver Bearman,29,177,9,10,2.0,1.0,1,1,1
2025,22,Las Vegas Grand Prix,Haas F1 Team,Oliver Bearman,Esteban Ocon,20,24,10,9,1.0,2.0,0,0,1
2025,22,Las Vegas Grand Prix,McLaren,Lando Norris,Oscar Piastri,26,148,,,,,,1,
2025,22,Las Vegas Grand Prix,McLaren,Oscar Piastri,Lando Norris,24,67,,,,,,0,
2025,22,Las Vegas Grand Prix,Mercedes,Andrea Kimi Antonelli,George Russell,19,21,3,2,15.0,18.0,0,0,1
2025,22,Las Vegas Grand Prix,Mercedes,George Russell,Andrea Kimi Antonelli,27,149,2,3,18.0,15.0,1,1,1
2025,22,Las Vegas Grand Prix,RB F1 Team,Isack Hadjar,Liam Lawson,21,21,6,14,8.0,0.0,1,0,1
2025,22,Las Vegas Grand Prix,RB F1 Team,Liam Lawson,Isack Hadjar,23,32,14,6,0.0,8.0,0,1,0
2025,22,Las Vegas Grand Prix,Red Bull,Max Verstappen,Yuki Tsunoda,28,230,1,12,25.0,0.0,1,1,1
2025,22,Las Vegas Grand Prix,Red Bull,Yuki Tsunoda,Max Verstappen,25,109,12,1,0.0,25.0,0,0,0
2025,22,Las Vegas Grand Prix,Sauber,Gabriel Bortoleto,Nico Hülkenberg,21,21,,,,,,0,
2025,22,Las Vegas Grand Prix,Sauber,Nico Hülkenberg,Gabriel Bortoleto,38,247,,,,,,1,
2025,22,Las Vegas Grand Prix,Williams,Alexander Albon,Carlos Sainz,29,125,,,,,,0,
2025,22,Las Vegas Grand Prix,Williams,Carlos Sainz,Alexander Albon,31,226,,,,,,1,
2025,23,Qatar Grand Prix,Alpine F1 Team,Franco Colapinto,Pierre Gasly,22,24,14,16,0.0,0.0,1,0,1
2025,23,Qatar Grand Prix,Alpine F1 Team,Pierre Gasly,Franco Colapinto,29,175,16,14,0.0,0.0,0,1,0
2025,23,Qatar Grand Prix,Aston Martin,Fernando Alonso,Lance Stroll,44,423,,,,,,1,
2025,23,Qatar Grand Prix,Aston Martin,Lance Stroll,Fernando Alonso,27,187,,,,,,0,
2025,23,Qatar Grand Prix,Ferrari,Charles Leclerc,Lewis Hamilton,28,169,8,12,4.0,0.0,1,1,1
2025,23,Qatar Grand Prix,Ferrari,Lewis Hamilton,Charles Leclerc,40,378,12,8,0.0,4.0,0,0,0
2025,23,Qatar Grand Prix,Haas F1 Team,Esteban Ocon,Oliver Bearman,29,178,,,,,,0,
2025,23,Qatar Grand Prix,Haas F1 Team,Oliver Bearman,Esteban Ocon,20,25,,,,,,1,
2025,23,Qatar Grand Prix,McLaren,Lando Norris,Oscar Piastri,26,149,4,2,12.0,18.0,0,0,0
2025,23,Qatar Grand Prix,McLaren,Oscar Piastri,Lando Norris,24,68,2,4,18.0,12.0,1,1,1
2025,23,Qatar Grand Prix,Mercedes,Andrea Kimi Antonelli,George Russell,19,22,5,6,10.0,8.0,1,0,1
2025,23,Qatar Grand Prix,Mercedes,George Russell,Andrea Kimi Antonelli,27,150,6,5,8.0,10.0,0,1,1
2025,23,Qatar Grand Prix,RB F1 Team,Isack Hadjar,Liam Lawson,21,22,,,,,,1,
2025,23,Qatar Grand Prix,RB F1 Team,Liam Lawson,Isack Hadjar,23,33,,,,,,0,
2025,23,Qatar Grand Prix,Red Bull,Max Verstappen,Yuki Tsunoda,28,231,1,10,25.0,1.0,1,1,1
2025,23,Qatar Grand Prix,Red Bull,Yuki Tsunoda,Max Verstappen,25,110,10,1,1.0,25.0,0,0,0
2025,23,Qatar Grand Prix,Sauber,Gabriel Bortoleto,Nico Hülkenberg,21,22,,,,,,0,
2025,23,Qatar Grand Prix,Sauber,Nico Hülkenberg,Gabriel Bortoleto,38,248,,,,,,1,
2025,23,Qatar Grand Prix,Williams,Alexander Albon,Carlos Sainz,29,126,11,3,0.0,15.0,0,0,0
2025,23,Qatar Grand Prix,Williams,Carlos Sainz,Alexander Albon,31,227,3,11,15.0,0.0,1,1,1
2025,24,Abu Dhabi Grand Prix,Alpine F1 Team,Franco Colapinto,Pierre Gasly,22,25,20,19,0.0,0.0,0,0,1
2025,24,Abu Dhabi Grand Prix,Alpine F1 Team,Pierre Gasly,Franco Colapinto,29,176,19,20,0.0,0.0,1,1,1
2025,24,Abu Dhabi Grand Prix,Aston Martin,Fernando Alonso,Lance Stroll,44,424,6,10,8.0,1.0,1,1,1
2025,24,Abu Dhabi Grand Prix,Aston Martin,Lance Stroll,Fernando Alonso,27,188,10,6,1.0,8.0,0,0,0
2025,24,Abu Dhabi Grand Prix,Ferrari,Charles Leclerc,Lewis Hamilton,28,170,4,8,12.0,4.0,1,1,1
2025,24,Abu Dhabi Grand Prix,Ferrari,Lewis Hamilton,Charles Leclerc,40,379,8,4,4.0,12.0,0,0,0
2025,24,Abu Dhabi Grand Prix,Haas F1 Team,Esteban Ocon,Oliver Bearman,29,179,7,12,6.0,0.0,1,1,1
2025,24,Abu Dhabi Grand Prix,Haas F1 Team,Oliver Bearman,Esteban Ocon,20,26,12,7,0.0,6.0,0,0,0
2025,24,Abu Dhabi Grand Prix,McLaren,Lando Norris,Oscar Piastri,26,150,3,2,15.0,18.0,0,1,1
2025,24,Abu Dhabi Grand Prix,McLaren,Oscar Piastri,Lando Norris,24,69,2,3,18.0,15.0,1,0,1
2025,24,Abu Dhabi Grand Prix,Mercedes,Andrea Kimi Antonelli,George Russell,19,23,15,5,0.0,10.0,0,0,0
2025,24,Abu Dhabi Grand Prix,Mercedes,George Russell,Andrea Kimi Antonelli,27,151,5,15,10.0,0.0,1,1,1
2025,24,Abu Dhabi Grand Prix,RB F1 Team,Isack Hadjar,Liam Lawson,21,23,17,18,0.0,0.0,1,1,1
2025,24,Abu Dhabi Grand Prix,RB F1 Team,Liam Lawson,Isack Hadjar,23,34,18,17,0.0,0.0,0,0,1
2025,24,Abu Dhabi Grand Prix,Red Bull,Max Verstappen,Yuki Tsunoda,28,232,1,14,25.0,0.0,1,1,1
2025,24,Abu Dhabi Grand Prix,Red Bull,Yuki Tsunoda,Max Verstappen,25,111,14,1,0.0,25.0,0,0,0
2025,24,Abu Dhabi Grand Prix,Sauber,Gabriel Bortoleto,Nico Hülkenberg,21,23,11,9,0.0,2.0,0,1,0
2025,24,Abu Dhabi Grand Prix,Sauber,Nico Hülkenberg,Gabriel Bortoleto,38,249,9,11,2.0,0.0,1,0,1
2025,24,Abu Dhabi Grand Prix,Williams,Alexander Albon,Carlos Sainz,29,127,16,13,0.0,0.0,0,0,0
2025,24,Abu Dhabi Grand Prix,Williams,Carlos Sainz,Alexander Albon,31,228,13,16,0.0,0.0,1,1,1"""
```
