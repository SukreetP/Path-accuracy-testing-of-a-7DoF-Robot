package application;
import java.io.BufferedReader;
import java.io.FileReader;
import java.io.IOException;
import java.util.ArrayList;
import java.util.Arrays; 

public class CSVtoArrayList {
	 public static float[] csvToFloatConverter {
		BufferedReader buffer = null;
		try {
			String line;
			buffer = new BufferedReader(new FileReader("a.csv"));

			// reads File line by line
			while ((line = Buffer.readLine()) != null) {
				float[] resultFloatArray = Arrays.copyOf(csvToArrayList(line), line.length() );   // Function call

				// Test: Outputs Float Array List to check if the conversion was performed correctly
				/*
				for (int i = 0; i < resultFloatArray.length; i++) {
						System.out.println("Output needed in Sunrise Workbench :  "  + resultFloatArray[i]);
				}
				*/
				return resultFloatArray;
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
	}
	
	// Utility which converts CSV to ArrayList using Split Operation
	public static float[] csvToArrayList(String csvData) {
		ArrayList<String> stringArrayList = new ArrayList<String>();
		float[] stringToFloatArray;

		if (csvData != null) {
			String[] splitData = csvData.split("\\s*,\\s*");
			for (int i = 0; i < splitData.length; i++) {
				if (!(splitData[i] == null) || !(splitData[i].length() == 0)) {
					stringArrayList.add(splitData[i].trim());
	                //Float array
					stringToFloatArray[i]= Float.parseFloat(stringArrayList.get(i));
      	   				//System.out.println("float array Element :  "  + float_array[i]);
				}
			}
		}
		return stringToFloatArray;
	}
	
}
