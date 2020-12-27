package application;

import java.io.BufferedReader;
import java.io.FileReader;
import java.io.IOException;
import java.util.ArrayList;


public class CSVtoArrayList {
	//create an array to store the list of configurations
	public static  ArrayList<String> Result = new ArrayList<String>();
	
    public static ArrayList<String> convert() {

            BufferedReader Buffer = null;

            try {
                    String Line;
                    Buffer = new BufferedReader(new FileReader("E://A1.csv"));

                    // Read file line by line
                    while ((Line = Buffer.readLine()) != null) {
                        //System.out.println("CSV data: " + Line);
                    	//create an array to store the list of configurations
                        System.out.println("Converted ArrayList data: " + CSVtoArrayList(Line) + "\n");
                    }

            } catch (IOException e) {
                    e.printStackTrace();
            } finally {
                    try {
                            if (Buffer != null) Buffer.close();
                    } catch (IOException Exception) {
                            Exception.printStackTrace();
                    }
            }
			return Result;
    }

    // Converting CSV to ArrayList using Split Operation using regex
    public static ArrayList<String> CSVtoArrayList(String CSV) {
            

            if (CSV != null) {
                    String[] splitData = CSV.split("\\s*,\\s*");
                    for (int i = 0; i < splitData.length; i++) {
                            if (!(splitData[i] == null) || !(splitData[i].length() == 0)) {
                            	//An array to store the list of configurations
                                   Result.add(splitData[i].trim());
                            }
                    }
            }

            return Result;
    }
}
