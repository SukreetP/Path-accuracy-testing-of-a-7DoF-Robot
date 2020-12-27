package application;


import static com.kuka.roboticsAPI.motionModel.BasicMotions.lin;
import static com.kuka.roboticsAPI.motionModel.BasicMotions.ptp;
import static com.kuka.roboticsAPI.motionModel.BasicMotions.ptpHome;

import java.util.ArrayList;
import java.util.Arrays;
import java.lang.*; 
import java.util.concurrent.TimeUnit;

import com.kuka.roboticsAPI.applicationModel.RoboticsAPIApplication;
import com.kuka.roboticsAPI.deviceModel.LBR;
import com.kuka.roboticsAPI.deviceModel.LBRE1Redundancy;
import com.kuka.roboticsAPI.executionModel.CommandInvalidException;
import com.kuka.roboticsAPI.geometricModel.Frame;
import com.kuka.roboticsAPI.motionModel.LIN;
import com.kuka.roboticsAPI.motionModel.PTP;
import com.kuka.roboticsAPI.sensorModel.DataRecorder;
import com.kuka.roboticsAPI.sensorModel.DataRecorder.AngleUnit;
import com.kuka.roboticsAPI.uiModel.ApplicationDialogType;
import application.CSVtoArrayList;

public class linsquare2  extends  RoboticsAPIApplication {
	private LBR lbr;

	double[] startPoint = new double[]{
			0.265,0.255,-2.94,2.07,0.77,0.66,2.59}; 
	//double[] startPoint = new double[]{
			//Math.toRadians(10.19),Math.toRadians(115.39),Math.toRadians(78.25),Math.toRadians(118.62),Math.toRadians(26.33),Math.toRadians(99.93), Math.toRadians(-81.81)};

	double[] secPoint = new double[]{
			-0.456,0.6155,-2.5776,1.9417,};

	double[] thirdpoint = new double[]{
			Math.toRadians(-2.91),Math.toRadians(59.59),Math.toRadians(98.03),Math.toRadians(46.57),Math.toRadians(-7.41),Math.toRadians(56.87), Math.toRadians(-108.39)};

	
	private final static String informationText=
			"This application is intended for floor mounted robots!"+ "\n" +
			"\n" +
			"The robot moves as per the given program " +
			"given path will be executed." + "\n" +
			"In a next step the robot will move in nullspace by ? in both directions.";

	public void initialize() {		
		lbr = getContext().getDeviceFromType(LBR.class);
	}

	public void run() {		
		getLogger().info("Show modal dialog and wait for user to confirm");
        int isCancel = getApplicationUI().displayModalDialog(ApplicationDialogType.QUESTION, informationText, "OK", "Cancel");
        if (isCancel == 1)
        {
            return;
        }
        
        ArrayList<String> Configurations = new ArrayList<String>();
        //ArrayList<Float> Configurations = new ArrayList<Float>();
        CSVtoArrayList.convert();
        Configurations = CSVtoArrayList.Result;
        String[] Configurations_flat = Configurations.toArray(new String[Configurations.size()]);
        
        
        //Create an iterator to access the configurations      
        //Create a for loop to create a frame        
        
//        Frame current = lbr.getCurrentCartesianPosition(lbr.getFlange());        
        LBRE1Redundancy newRedundancyInformation = new LBRE1Redundancy().setE1(Math.toRadians(69.75));
        // Log or recording
        DataRecorder rec = new DataRecorder("Recording_10.log",-1,TimeUnit.SECONDS,1);


		rec.addCurrentJointPosition(lbr, AngleUnit.Degree);
		//rec.addCurrentCartesianPositionXYZ(current);
		rec.enable();
	
        rec.startRecording();
        // Goes to a point using Ptp motion from home position
        PTP p1 = ptp(startPoint);
		//lbr.move(ptpHome());
		
		try {
	
			p1.setJointVelocityRel(0.25);
			lbr.move(p1);
			//boolean result = getObserverManager().waitFor(null, 30, TimeUnit.SECONDS);
		}
		catch(CommandInvalidException e){
			lbr.move(ptpHome());
		}
		
     // ADDED FOR LOOP for extracting ArrayList from CSVArrayList.Java and passing to SetX().SetY()...method
        LIN linTostep;
                     

      /*  double override = 0.5;
		getApplicationControl().setApplicationOverride(override);
		lbr.move(ptpHome());
		lbr.move(ptp(0.265,0.255,-2.94,2.07,0.77,0.66,2.59));
		Frame current = lbr.getCurrentCartesianPosition(lbr.getFlange());
		Frame step = current.setX(553.00).setY(172.51).setZ(406.13).setAlphaRad(Math.toRadians(170.49)).setBetaRad(Math.toRadians(76.05)).setGammaRad(Math.toRadians(169.73));
        lbr.move(lin(step));
        */
        
        
       
        System.out.println("length of " + Configurations_flat.length+ "\n");
        for( int i=0; i<Configurations_flat.length;i=i+7){
        	Frame current = lbr.getCurrentCartesianPosition(lbr.getFlange());
        	Frame step = current.setX(Float.parseFloat(Configurations_flat[i])).setY(Float.parseFloat(Configurations_flat[i+1])).setZ(Float.parseFloat(Configurations_flat[i+2])).setAlphaRad(Float.parseFloat(Configurations_flat[i+3])).setBetaRad(Float.parseFloat(Configurations_flat[i+4])).setGammaRad(Float.parseFloat(Configurations_flat[i+5]));
        	System.out.println(Configurations_flat[i].getClass());
        	float abc = Float.parseFloat(Configurations_flat[i]);
        	System.out.println(abc.getClass().getName());
//        	Frame step = new Frame(current).setX(Float.parseFloat(Configurations_flat[i])).setY(Float.parseFloat(Configurations_flat[i+1])).setZ(Float.parseFloat(Configurations_flat[i+2])).setAlphaRad(Float.parseFloat(Configurations_flat[i+3])).setBetaRad(Float.parseFloat(Configurations_flat[i+4])).setGammaRad(Float.parseFloat(Configurations_flat[i+5]));

        	step.setRedundancyInformation(lbr, newRedundancyInformation.setE1((Float.parseFloat(Configurations_flat[i+6]))));
		    System.out.println("Address " + step.toString() + "\n");
		   // linTostep.ptp(step);
		    linTostep = lin(step);
		    System.out.println("LinTostep " + linTostep.toString() + "\n");
		    	try {
		    		linTostep.setJointVelocityRel(0.25);
		    		lbr.move(linTostep);
		    	}
		    	catch(CommandInvalidException e){
		    		System.out.println("Point cannot be reached");
		    		lbr.move(ptpHome());
		    	}}
		   
       
     /*   Frame step_1 = new Frame(current).setX(400).setY(-300).setZ(300).setAlphaRad(-1.57).setBetaRad(1.304).setGammaRad(-1.57);
		step_1.setRedundancyInformation(lbr, newRedundancyInformation);
		//step_1 = new Frame(current).setX(400);
		Frame step_2 = new Frame(current).setX(400).setY(300).setZ(300).setAlphaRad(1.57).setBetaRad(1.30).setGammaRad(1.57);
		step_2.setRedundancyInformation(lbr, newRedundancyInformation.setE1(Math.toRadians(105.43)));
		//Step 2 is leading to self collision
		
		Frame step_3 = new Frame(current).setX(400).setY(240).setZ(700).setAlphaRad(0.50).setBetaRad(1.16).setGammaRad(0.50);
		step_3.setRedundancyInformation(lbr, newRedundancyInformation.setE1(Math.toRadians(105.42)));
		*/
		    // To record Joint positions  
       	//rec.addCurrentJointPosition(lbr, AngleUnit.Degree);
		//rec.addCurrentCartesianPositionXYZ(current);
		//rec.enable();
		
		//lbr.move(ptpHome());
		getLogger().info("Move to start position of the square motion");	

	/*
		//rec.startRecording();
		PTP p2 = ptp(startPoint);
		//lbr.move(ptpHome());
		
		try {
			p2.setJointVelocityRel(0.25);
			lbr.move(p2);
		}
		catch(CommandInvalidException e){
			lbr.move(ptpHome());
		}
		PTP p3 = ptp(secPoint);
		//lbr.move(ptpHome());
		
		try {
			
			p3.setJointVelocityRel(0.25);
			lbr.move(p3);
		}
		catch(CommandInvalidException e){
			lbr.move(ptpHome());
		}
		try {
			p3 = ptp(thirdpoint);
			p3.setJointVelocityRel(0.25);
			lbr.move(p1);
		}
		catch(CommandInvalidException e){
			lbr.move(ptpHome());
		}*/
		
		lbr.move(ptpHome()); 
		rec.stopRecording(); // Corresponding rec.startRecording() starts before taking data from CSV file
		
	}
}
