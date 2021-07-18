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


public class Cartesian_test extends RoboticsAPIApplication {
	@Inject
    private LBR iiwa7; //Cartesian_test_2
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
            //arm angle 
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
			//Logger Function
			//getLogger().info("Show modal dialog and wait for user to confirm");
			//int isCancel = getApplicationUI().displayModalDialog(ApplicationDialogType.QUESTION, informationText, "OK", "Cancel");
			//if (isCancel == 1)
			//{
			//	return;
			//}
			// Log or recording
			DataRecorder rec = new DataRecorder("Recording_Cartesian_Test_1.log",600,TimeUnit.SECONDS,10);


			rec.addCurrentJointPosition(iiwa7, AngleUnit.Degree);
			//rec.addCurrentCartesianPositionXYZ(current);
			
			double override = 0.3;
			getApplicationControl().setApplicationOverride(override);
			iiwa7.move(ptpHome());
			
			//path 1
			System.out.println("Point 1 \n");
			iiwa7.move(ptp(0.440695636128568,0.626049602690366,0,-1.8893538218689,0.527089434102287,-1.01211643323151,-0.299149433791828));
			Frame P1 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

			iiwa7.move(ptpHome());
			System.out.println("Point 2 \n");
			iiwa7.move(ptp(0.440695636128568,0.172962128872638,0,-1.38282436635511,1.60238678625599,-0.440870169053768,-1.60570291183478));
			Frame P2 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

			iiwa7.move(ptpHome());
			System.out.println("Point 3 \n");
			iiwa7.move(ptp(-0.440695636128568,0.172962128872638,0,-1.38282436635511,-1.60238678625599,-0.440870169053768,1.60570291183478));
			Frame P3 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

			iiwa7.move(ptpHome());
			System.out.println("Point 4 \n");
			iiwa7.move(ptp(-0.440695636128568,0.626049602690366,0,-1.8893538218689,-0.527089434102287,-1.01211643323151,0.299149433791828));
			Frame P4 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

			iiwa7.move(ptpHome());
			
			//path 2
			System.out.println("Point 5 \n");
			iiwa7.move(ptp(0.615752160103599,0.706509281207304,0,-1.72822502532479,0.749269847881166,-1.01211643323151,-0.457974395723312));
			Frame P5 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

			iiwa7.move(ptpHome());
			System.out.println("Point 6 \n");
			iiwa7.move(ptp(0.615752160103599,0.304210888622612,0,-1.22050874591963,1.63554804204389,-0.617148423505195,-1.65020880776064));
			Frame P6 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

			iiwa7.move(ptpHome());
			System.out.println("Point 7 \n");
			iiwa7.move(ptp(-0.615752160103599,0.304210888622612,0,-1.22050874591963,-1.63554804204389,-0.617148423505195,1.65020880776064));
			Frame P7 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

			iiwa7.move(ptpHome());
			System.out.println("Point 8 \n");
			iiwa7.move(ptp(-0.615752160103599,0.706509281207304,0,-1.72822502532479,-0.749269847881166,-1.01211643323151,0.457974395723312));
			Frame P8 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

			iiwa7.move(ptpHome());

			//path 3
			System.out.println("Point 9 \n");
			iiwa7.move(ptp(0.335103216382911,0.862890782185996,0,-1.4154620233674,0.491833783212002,-0.770562864755497,-0.367042741694408));
			Frame P9 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

			iiwa7.move(ptpHome());
			System.out.println("Point 10 \n");
			iiwa7.move(ptp(0.335103216382911,0.56007615696498,0,-0.856956662729216,1.98409029366715,-0.367391807544806,-2.01009569952187));
			Frame P10 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

			iiwa7.move(ptpHome());
			System.out.println("Point 11 \n");
			iiwa7.move(ptp(-0.335103216382911,0.56007615696498,0,-0.856956662729216,-1.98409029366715,-0.367391807544806,2.01009569952187));
			Frame P11 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

			iiwa7.move(ptpHome());
			System.out.println("Point 12 \n");
			iiwa7.move(ptp(-0.335103216382911,0.862890782185996,0,-1.4154620233674,-0.491833783212002,-0.770562864755497,0.367042741694408));
			Frame P12 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

			iiwa7.move(ptpHome());

			//path 4
			System.out.println("Point 13 \n");
			iiwa7.move(ptp(0.481536340625236,0.943350460702935,0,-1.25454266633352,0.727453232231237,-0.770562864755497,-0.568453737374553));
			Frame P13 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

			iiwa7.move(ptpHome());
			System.out.println("Point 14 \n");
			iiwa7.move(ptp(0.481536340625236,0.70493848488051,0,-0.625002405139169,1.99857652645871,-0.534070751110265,-2.05791772102651));
			Frame P14 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

			iiwa7.move(ptpHome());
			System.out.println("Point 15 \n");
			iiwa7.move(ptp(-0.481536340625236,0.70493848488051,0,-0.625002405139169,-1.99857652645871,-0.534070751110265,2.05791772102651));
			Frame P15 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

			iiwa7.move(ptpHome());
			System.out.println("Point 16 \n");
			iiwa7.move(ptp(-0.481536340625236,0.943350460702935,0,-1.25454266633352,-0.727453232231237,-0.770562864755497,0.568453737374553));
			Frame P16 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

			iiwa7.move(ptpHome());

			//path 5
			System.out.println("Point 17 \n");
			iiwa7.move(ptp(0.288328392429463,1.23342418238439,0,-0.956964028868491,0.472111562664466,-0.675442420521806,-0.379260046458368));
			Frame P17 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

			iiwa7.move(ptpHome());
			System.out.println("Point 18 \n");
			iiwa7.move(ptp(0.288328392429463,0.994837673636768,0,-0.981224105471212,0.644724625686705,-0.492880980763199,-0.585034365268499));
			Frame P18 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

			iiwa7.move(ptpHome());
			System.out.println("Point 19 \n");
			iiwa7.move(ptp(-0.288328392429463,0.994837673636768,0,-0.981224105471212,-0.644724625686705,-0.492880980763199,0.585034365268499));
			Frame P19 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

			iiwa7.move(ptpHome());
			System.out.println("Point 20 \n");
			iiwa7.move(ptp(-0.288328392429463,1.23342418238439,0,-0.956964028868491,-0.472111562664466,-0.675442420521806,0.379260046458368));
			Frame P20 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

			iiwa7.move(ptpHome());

			//path 6
			System.out.println("Point 21 \n");
			iiwa7.move(ptp(0.41870448755344,1.40621177833183,0,-0.704065820254513,0.713839664065681,-0.670031899840623,-0.596379005406462));
			Frame P21 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

			iiwa7.move(ptpHome());
			System.out.println("Point 22 \n");
			iiwa7.move(ptp(0.41870448755344,1.10043009338242,0,-0.778242313464272,0.972846525061639,-0.514348530562729,-0.906873079336254));
			Frame P22 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

			iiwa7.move(ptpHome());
			System.out.println("Point 23 \n");
			iiwa7.move(ptp(-0.41870448755344,1.10043009338242,0,-0.778242313464272,-0.972846525061639,-0.514348530562729,0.906873079336254));
			Frame P23 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

			iiwa7.move(ptpHome());
			System.out.println("Point 24 \n");
			iiwa7.move(ptp(-0.41870448755344,1.40621177833183,0,-0.704065820254513,-0.713839664065681,-0.670031899840623,0.596379005406462));
			Frame P24 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());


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
			iiwa7.move(ptp(P4));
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
			

			iiwa7.move(ptpHome());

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
			iiwa7.move(ptp(P8));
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

			iiwa7.move(ptpHome());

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
			iiwa7.move(ptp(P12));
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

			iiwa7.move(ptpHome());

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
			iiwa7.move(ptp(P16));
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
			
			iiwa7.move(ptpHome());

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
			iiwa7.move(ptp(P20));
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

			iiwa7.move(ptpHome());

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
			iiwa7.move(ptp(P24));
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

			iiwa7.move(ptpHome());
			rec.stopRecording();
			}
		}

