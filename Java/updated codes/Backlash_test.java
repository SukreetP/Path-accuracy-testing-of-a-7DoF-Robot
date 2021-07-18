package application;


import java.util.concurrent.TimeUnit;
import java.io.*;
import java.net.DatagramPacket;
import java.net.DatagramSocket;
import java.net.InetAddress;
import java.net.ServerSocket;
import java.net.Socket;
import java.net.SocketException;
import java.net.UnknownHostException;  
import javax.inject.Inject;
import com.kuka.roboticsAPI.applicationModel.RoboticsAPIApplication;
import static com.kuka.roboticsAPI.motionModel.BasicMotions.*;
import com.kuka.roboticsAPI.deviceModel.LBR;

import javax.inject.Inject;
import com.kuka.roboticsAPI.applicationModel.RoboticsAPIApplication;
import static com.kuka.roboticsAPI.motionModel.BasicMotions.*;

import com.kuka.roboticsAPI.deviceModel.LBR;
import com.kuka.roboticsAPI.geometricModel.Frame;
import com.kuka.roboticsAPI.sensorModel.DataRecorder;
import com.kuka.roboticsAPI.sensorModel.DataRecorder.AngleUnit;
import com.kuka.roboticsAPI.uiModel.ApplicationDialogType;


public class Backlash_test extends RoboticsAPIApplication {
    @Inject
    private LBR iiwa7; //backlash
    //Socket Program
    private DatagramSocket socket;
	private int port = 30000; 
	private String IP_laptop = "10.1.1.168";
	
	public void sendMessage(String msg, InetAddress address, int port){
			try {  
				byte[] bufferO = new byte[1024];
				bufferO = msg.getBytes();    
				DatagramPacket packet = new DatagramPacket(bufferO, bufferO.length,address, port);
				DatagramSocket socket = new DatagramSocket(); 
				socket.send(packet); 
				System.out.println(socket.isConnected());
				socket.close();
				System.out.println(socket.isConnected());
			} catch (UnknownHostException e) { e.printStackTrace(); } 
			  catch (IOException e) 		 { e.printStackTrace();  }  
	}
	public void sendMessage(String msg){
		try {  
			byte[] bufferO = new byte[1024];
			bufferO = msg.getBytes();    
			DatagramPacket packet = new DatagramPacket(bufferO, bufferO.length, InetAddress.getByName(IP_laptop), port);
			socket.send(packet); 
		} catch (UnknownHostException e) { e.printStackTrace(); } 
		  catch (IOException e) 		 { e.printStackTrace();  }  
}
	

    private final static String informationText=
            "Press 'OK' to proceed!"+ "\n" +
                    "\n" +
                    "The robot moves as per the given program " +
                    "given path will be executed." + "\n" +
                    "In a next step the robot will move in nullspace by ? in both directions.";



        @Override
        public void initialize() {
            // initialize your application here
            // Socket program
            		try {
			socket = new DatagramSocket(port);
		} catch (IOException e) {
			e.printStackTrace();
			System.exit(1);
		}
            //Arm angle 
            iiwa7 = getContext().getDeviceFromType(LBR.class);
        }

        @Override
        public void dispose() {
        if (socket.isConnected()){
			socket.close();
		}
        }

    @Override
    public void run() {
            
            // Log or recording
                    
            

            //arm angle
            DataRecorder rec = new DataRecorder("Recording_Backlash_Test_1.log",600,TimeUnit.SECONDS,10);


            rec.addCurrentJointPosition(iiwa7, AngleUnit.Degree);
            //rec.addCurrentCartesianPositionXYZ(current);
            
            double override = 0.3;
            getApplicationControl().setApplicationOverride(override);
            iiwa7.move(ptpHome());

        //path 1
        System.out.println("Point 1 \n");
        iiwa7.move(ptp(0,0.8000589291,0,-1.54112573,0,-0.7705890447,0));
        Frame P1 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

        iiwa7.move(ptpHome());
        System.out.println("Point 2 \n");
        iiwa7.move(ptp(0,0.6433283623,0,-1.509884336,0,-0.5824163714,0));
        Frame P2 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

        iiwa7.move(ptpHome());

        //path 2
        System.out.println("Point 3 \n");
        iiwa7.move(ptp(0,0.8000589291,0,-1.54112573,0,-0.7705890447,0));
        Frame P3 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

        iiwa7.move(ptpHome());
        System.out.println("Point 4 \n");
        iiwa7.move(ptp(0,0.9882054225,0,-1.509884336,0,-0.9272934316,0));
        Frame P4 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

        iiwa7.move(ptpHome());

        //path 3
        System.out.println("Point 5 \n");
        iiwa7.move(ptp(0,0.8000589291,0,-1.54112573,0,-0.7705890447,0));
        Frame P5 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

        iiwa7.move(ptpHome());
        System.out.println("Point 6 \n");
        iiwa7.move(ptp(0.1724385301,0.8157668924,0,-1.509884336,0.2488839513,-0.7705628648,-0.1802925117));
        Frame P6 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

        iiwa7.move(ptpHome());

        //path 4
        System.out.println("Point 7 \n");
        iiwa7.move(ptp(0,0.8000589291,0,-1.54112573,0,-0.7705890447,0));
        Frame P7 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

        iiwa7.move(ptpHome());
        System.out.println("Point 8 \n");
        iiwa7.move(ptp(-0.1724385301,0.8157668924,0,-1.509884336,-0.2488839513,-0.7705628648,0.1802925117));
        Frame P8 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

        iiwa7.move(ptpHome());


        //path 5
        System.out.println("Point 9 \n");
        iiwa7.move(ptp(0,0.8000589291,0,-1.54112573,0,-0.7705890447,0));
        Frame P9 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

        iiwa7.move(ptpHome());
        System.out.println("Point 10 \n");
        iiwa7.move(ptp(0,1.370432529,0,-0.4005530633,0,-0.2001892652,0));
        Frame P10 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

        iiwa7.move(ptpHome());

        //path 6
        System.out.println("Point 11 \n");
        iiwa7.move(ptp(0,1.370432529,0,-0.4005530633,0,-0.2001892652,0));
        Frame P11 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

        iiwa7.move(ptpHome());
        System.out.println("Point 12 \n");
        iiwa7.move(ptp(0,1.288402054,0,-0.3108431398,0,-0.02844886681,0));
        Frame P12 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

        iiwa7.move(ptpHome());

        //path 7
        System.out.println("Point 13 \n");
        iiwa7.move(ptp(0,1.370432529,0,-0.4005530633,0,-0.2001892652,0));
        Frame P13 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

        iiwa7.move(ptpHome());
        System.out.println("Point 14 \n");
        iiwa7.move(ptp(0,1.542172927,0,-0.3108431398,0,-0.28221974,0));
        Frame P14 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

        iiwa7.move(ptpHome());

        //path 8
        System.out.println("Point 15 \n");
        iiwa7.move(ptp(0,1.370432529,0,-0.4005530633,0,-0.2001892652,0));
        Frame P15 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

        iiwa7.move(ptpHome());
        System.out.println("Point 16 \n");
        iiwa7.move(ptp(0.1267109037,1.41528749,0,-0.3108431398,0.6890559887,-0.2001892652,-0.679107612));
        Frame P16 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

        iiwa7.move(ptpHome());

        //path 9
        System.out.println("Point 17 \n");
        iiwa7.move(ptp(0,1.370432529,0,-0.4005530633,0,-0.2001892652,0));
        Frame P17 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

        iiwa7.move(ptpHome());
        System.out.println("Point 18 \n");
        iiwa7.move(ptp(-0.1267109037,1.41528749,0,-0.3108431398,-0.6890559887,-0.2001892652,0.679107612));
        Frame P18 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

        iiwa7.move(ptpHome());

        //path 10
        System.out.println("Point 19 \n");
        iiwa7.move(ptp(0,0.8000589291,0,-1.54112573,0,-0.7705890447,0));
        Frame P19= iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

        iiwa7.move(ptpHome());
        System.out.println("Point 20 \n");
        iiwa7.move(ptp(0,0.5585996084,0,-2.024389946,0,-1.012116433,0));
        Frame P20 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

        iiwa7.move(ptpHome());

        //path 11
        System.out.println("Point 21 \n");
        iiwa7.move(ptp(0,0.5585996084,0,-2.024389946,0,-1.012116433,0));
        Frame P21= iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

        iiwa7.move(ptpHome());
        System.out.println("Point 22 \n");
        iiwa7.move(ptp(0,0.3441789285,0,-1.98984988,0,-0.7632324819,0));
        Frame P22 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

        iiwa7.move(ptpHome());

        //path 12
        System.out.println("Point 23 \n");
        iiwa7.move(ptp(0,0.5585996084,0,-2.024389946,0,-1.012116433,0));
        Frame P23 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

        iiwa7.move(ptpHome());
        System.out.println("Point 24 \n");
        iiwa7.move(ptp(0,0.807389312,0,-1.98990224,0,-1.226442865,0));
        Frame P24 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

        iiwa7.move(ptpHome());

        //path 13
        System.out.println("Point 25 \n");
        iiwa7.move(ptp(0,0.5585996084,0,-2.024389946,0,-1.012116433,0));
        Frame P25 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

        iiwa7.move(ptpHome());
        System.out.println("Point 26 \n");
        iiwa7.move(ptp(0.2316051917,0.5757841202,0,-1.98990224,0.2740166926,-1.012116433,-0.1478293876));
        Frame P26 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

        iiwa7.move(ptpHome());

        //path 14
        System.out.println("Point 27 \n");
        iiwa7.move(ptp(0,0.5585996084,0,-2.024389946,0,-1.012116433,0));
        Frame P27 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

        iiwa7.move(ptpHome());
        System.out.println("Point 28 \n");
        iiwa7.move(ptp(-0.2316051917,0.5757841202,0,-1.98990224,-0.2740166926,-1.012116433,0.1478293876));
        Frame P28 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

        iiwa7.move(ptpHome());
	
	  //Logger Function
            //getLogger().info("Show modal dialog and wait for user to confirm");
            //int isCancel = getApplicationUI().displayModalDialog(ApplicationDialogType.QUESTION, informationText, "OK", "Cancel");
            //if (isCancel == 1)
            //{
            //    return;
            //}
           
            // socket program
               
	System.out.println("Start"); 
	System.out.println("udpClient" ); 
	String message = "b";
		
	try {
			socket.setReuseAddress(true);
	} catch (SocketException e) {e.printStackTrace();}
		
	sendMessage(message);
	System.out.println("sent: " + message + " from port: " + socket.getLocalPort() );

	sendMessage(message);
	System.out.println("sent: " + message + " from port: " + socket.getLocalPort() );
		
	socket.close();
	System.out.println(socket.isConnected());
		
	getLogger().info("Show modal dialog and wait for user to confirm");
    int isCancel = getApplicationUI().displayModalDialog(ApplicationDialogType.QUESTION, informationText, "OK", "Cancel");
    if (isCancel == 1)
    {
        return;
    }		

        rec.enable();
        rec.startRecording();

        iiwa7.move(ptpHome());

        iiwa7.move(ptp(P1));
        try {
			Thread.sleep(500);
		} catch (InterruptedException e) {
			// TODO Automatisch generierter Erfassungsblock
			e.printStackTrace();
		}
        iiwa7.move(lin(P2));
        try {
			Thread.sleep(500);
		} catch (InterruptedException e) {
			// TODO Automatisch generierter Erfassungsblock
			e.printStackTrace();
		}
        iiwa7.move(lin(P1));
        try {
			Thread.sleep(500);
		} catch (InterruptedException e) {
			// TODO Automatisch generierter Erfassungsblock
			e.printStackTrace();
		}

        iiwa7.move(ptp(P3));
        try {
			Thread.sleep(500);
		} catch (InterruptedException e) {
			// TODO Automatisch generierter Erfassungsblock
			e.printStackTrace();
		}
        iiwa7.move(lin(P4));
        try {
			Thread.sleep(500);
		} catch (InterruptedException e) {
			// TODO Automatisch generierter Erfassungsblock
			e.printStackTrace();
		}
        iiwa7.move(lin(P3));
        try {
			Thread.sleep(500);
		} catch (InterruptedException e) {
			// TODO Automatisch generierter Erfassungsblock
			e.printStackTrace();
		}

        iiwa7.move(ptp(P5));
        try {
			Thread.sleep(500);
		} catch (InterruptedException e) {
			// TODO Automatisch generierter Erfassungsblock
			e.printStackTrace();
		}
        iiwa7.move(lin(P6));
        try {
			Thread.sleep(500);
		} catch (InterruptedException e) {
			// TODO Automatisch generierter Erfassungsblock
			e.printStackTrace();
		}
        iiwa7.move(lin(P5));
        try {
			Thread.sleep(500);
		} catch (InterruptedException e) {
			// TODO Automatisch generierter Erfassungsblock
			e.printStackTrace();
		}


        iiwa7.move(ptp(P7));
        try {
			Thread.sleep(500);
		} catch (InterruptedException e) {
			// TODO Automatisch generierter Erfassungsblock
			e.printStackTrace();
		}
        iiwa7.move(lin(P8));
        try {
			Thread.sleep(500);
		} catch (InterruptedException e) {
			// TODO Automatisch generierter Erfassungsblock
			e.printStackTrace();
		}
        iiwa7.move(lin(P7));
        try {
			Thread.sleep(500);
		} catch (InterruptedException e) {
			// TODO Automatisch generierter Erfassungsblock
			e.printStackTrace();
		}

        iiwa7.move(ptp(P9));
        try {
			Thread.sleep(500);
		} catch (InterruptedException e) {
			// TODO Automatisch generierter Erfassungsblock
			e.printStackTrace();
		}
        iiwa7.move(lin(P10));
        try {
			Thread.sleep(500);
		} catch (InterruptedException e) {
			// TODO Automatisch generierter Erfassungsblock
			e.printStackTrace();
		}
        iiwa7.move(lin(P9));
        try {
			Thread.sleep(500);
		} catch (InterruptedException e) {
			// TODO Automatisch generierter Erfassungsblock
			e.printStackTrace();
		}

        iiwa7.move(ptp(P11));
        try {
			Thread.sleep(500);
		} catch (InterruptedException e) {
			// TODO Automatisch generierter Erfassungsblock
			e.printStackTrace();
		}
        iiwa7.move(lin(P12));
        try {
			Thread.sleep(500);
		} catch (InterruptedException e) {
			// TODO Automatisch generierter Erfassungsblock
			e.printStackTrace();
		}
        iiwa7.move(lin(P11));
        try {
			Thread.sleep(500);
		} catch (InterruptedException e) {
			// TODO Automatisch generierter Erfassungsblock
			e.printStackTrace();
		}

        iiwa7.move(ptp(P13));
        try {
			Thread.sleep(500);
		} catch (InterruptedException e) {
			// TODO Automatisch generierter Erfassungsblock
			e.printStackTrace();
		}
        iiwa7.move(lin(P14));
        try {
			Thread.sleep(500);
		} catch (InterruptedException e) {
			// TODO Automatisch generierter Erfassungsblock
			e.printStackTrace();
		}
        iiwa7.move(lin(P13));
        try {
			Thread.sleep(500);
		} catch (InterruptedException e) {
			// TODO Automatisch generierter Erfassungsblock
			e.printStackTrace();
		}

        iiwa7.move(ptp(P15));
        try {
			Thread.sleep(500);
		} catch (InterruptedException e) {
			// TODO Automatisch generierter Erfassungsblock
			e.printStackTrace();
		}
        iiwa7.move(lin(P16));
        try {
			Thread.sleep(500);
		} catch (InterruptedException e) {
			// TODO Automatisch generierter Erfassungsblock
			e.printStackTrace();
		}
        iiwa7.move(lin(P15));
        try {
			Thread.sleep(500);
		} catch (InterruptedException e) {
			// TODO Automatisch generierter Erfassungsblock
			e.printStackTrace();
		}

        iiwa7.move(ptp(P17));
        try {
			Thread.sleep(500);
		} catch (InterruptedException e) {
			// TODO Automatisch generierter Erfassungsblock
			e.printStackTrace();
		}
        iiwa7.move(lin(P18));
        try {
			Thread.sleep(500);
		} catch (InterruptedException e) {
			// TODO Automatisch generierter Erfassungsblock
			e.printStackTrace();
		}
        iiwa7.move(lin(P17));
        try {
			Thread.sleep(500);
		} catch (InterruptedException e) {
			// TODO Automatisch generierter Erfassungsblock
			e.printStackTrace();
		}

        iiwa7.move(ptp(P19));
        try {
			Thread.sleep(500);
		} catch (InterruptedException e) {
			// TODO Automatisch generierter Erfassungsblock
			e.printStackTrace();
		}
        iiwa7.move(lin(P20));
        try {
			Thread.sleep(500);
		} catch (InterruptedException e) {
			// TODO Automatisch generierter Erfassungsblock
			e.printStackTrace();
		}
        iiwa7.move(lin(P19));
        try {
			Thread.sleep(500);
		} catch (InterruptedException e) {
			// TODO Automatisch generierter Erfassungsblock
			e.printStackTrace();
		}

        iiwa7.move(ptp(P21));
        try {
			Thread.sleep(500);
		} catch (InterruptedException e) {
			// TODO Automatisch generierter Erfassungsblock
			e.printStackTrace();
		}
        iiwa7.move(lin(P22));
        try {
			Thread.sleep(500);
		} catch (InterruptedException e) {
			// TODO Automatisch generierter Erfassungsblock
			e.printStackTrace();
		}
        iiwa7.move(lin(P21));
        try {
			Thread.sleep(500);
		} catch (InterruptedException e) {
			// TODO Automatisch generierter Erfassungsblock
			e.printStackTrace();
		}


        iiwa7.move(ptp(P23));
        try {
			Thread.sleep(500);
		} catch (InterruptedException e) {
			// TODO Automatisch generierter Erfassungsblock
			e.printStackTrace();
		}
        iiwa7.move(lin(P24));
        try {
			Thread.sleep(500);
		} catch (InterruptedException e) {
			// TODO Automatisch generierter Erfassungsblock
			e.printStackTrace();
		}
        iiwa7.move(lin(P23));
        try {
			Thread.sleep(500);
		} catch (InterruptedException e) {
			// TODO Automatisch generierter Erfassungsblock
			e.printStackTrace();
		}

        iiwa7.move(ptp(P25));
        try {
			Thread.sleep(500);
		} catch (InterruptedException e) {
			// TODO Automatisch generierter Erfassungsblock
			e.printStackTrace();
		}
        iiwa7.move(lin(P26));
        try {
			Thread.sleep(500);
		} catch (InterruptedException e) {
			// TODO Automatisch generierter Erfassungsblock
			e.printStackTrace();
		}
        iiwa7.move(lin(P25));
        try {
			Thread.sleep(500);
		} catch (InterruptedException e) {
			// TODO Automatisch generierter Erfassungsblock
			e.printStackTrace();
		}

        iiwa7.move(ptp(P27));
        try {
			Thread.sleep(500);
		} catch (InterruptedException e) {
			// TODO Automatisch generierter Erfassungsblock
			e.printStackTrace();
		}
        iiwa7.move(lin(P28));
        try {
			Thread.sleep(500);
		} catch (InterruptedException e) {
			// TODO Automatisch generierter Erfassungsblock
			e.printStackTrace();
		}
        iiwa7.move(lin(P27));
        try {
			Thread.sleep(500);
		} catch (InterruptedException e) {
			// TODO Automatisch generierter Erfassungsblock
			e.printStackTrace();
		}


        iiwa7.move(ptpHome());
        rec.stopRecording();
        }
    }
