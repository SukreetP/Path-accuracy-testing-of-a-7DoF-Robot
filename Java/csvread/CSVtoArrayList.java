 
import java.io.BufferedReader;
import java.io.FileReader;
import java.io.IOException;
import java.util.ArrayList;
import java.util.Arrays; 

 // change Configurations_flat in Sunrise to floated_array
public class CSVtoArrayList {
	public static void main(String[] args) {
		
		BufferedReader Buffer = null;
		
		try {
			String Line;
			Buffer = new BufferedReader(new FileReader("a.csv"));
			
			// How to read file in java line by line?
			while ((Line = Buffer.readLine()) != null) {			
       					
			float[] floated_array = Arrays.copyOf(CSVtoArrayList(Line), 8);   // Function call 
			for (int i = 0; i < 8; i++) {
					System.out.println("Output needed in Sunrise Workbench :  "  + floated_array[i]);
			}
			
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
	public static float[] CSVtoArrayList(String CSV) {
		ArrayList<String> Result = new ArrayList<String>();
		float[] float_array = new float[10];		
		
		if (CSV != null) {
			String[] splitData = CSV.split("\\s*,\\s*");
			for (int i = 0; i < splitData.length; i++) {
				if (!(splitData[i] == null) || !(splitData[i].length() == 0)) {
					Result.add(splitData[i].trim());
	 //Float array			  				
					float_array[i]= Float.parseFloat(Result.get(i));
      	   				//System.out.println("float array Element :  "  + float_array[i]);
					

				}
			}
		}


		return float_array;
		
		
    
	}
	
}
