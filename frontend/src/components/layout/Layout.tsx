import Header from './Header';
import Footer from './Footer';
import { Outlet } from 'react-router-dom';



const Layout = () => {
    return (
        <>
            <Header />
            <main className="flex-grow border">
                <div className='border'>
                    <h1>My First Component</h1>
                    <ol>
                        <li>Components: UI Building Blocks</li>
                        <li>Defining a Component</li>
                        <li>Using a Component</li>
                    </ol>
                </div>
                <div className='border'>
                    <h1>My First Component</h1>
                    <ol>
                        <li>Components: UI Building Blocks</li>
                        <li>Defining a Component</li>
                        <li>Using a Component</li>
                    </ol>
                </div>

            </main>
            <Footer />
        </>
    );
};

export default Layout;